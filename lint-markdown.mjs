import markdownIt from "markdown-it";
import { lint } from "markdownlint/sync";
import { globby } from "globby";
import relativeLinksRule from "markdownlint-rule-relative-links";

const files = await globby(["**/*.md", "!**/node_modules/**", "!venv/**"]);

const results = lint({
  config: {
    default: true,
    // Disable unordered list indentation rule, allowing flexible list indentation
    MD007: false,

    // Allow multiple consecutive blank lines
    MD012: false,

    // Disable line length limit, allowing lines to exceed default character limits
    MD013: false,

    // Allow multiple headings with the same content
    MD024: false,

    MD029: {
      style: "ordered",
    },

    // Disable blank lines required around lists
    MD032: false,

    // Allow inline HTML within Markdown content
    MD033: false,

    // Disable rule that flags bare URLs without angle brackets or proper linking
    MD034: false,

    // Horizontal rule style
    MD035: false,

    // Allow documents to start without a top-level heading (e.g., '# Title')
    MD041: false,

    // Disable rule that flags using 'bold' style instead of headers
    MD045: false,

    // Allow link reference definitions without using them in the document
    MD046: false,

    // Disable rule that flags duplicate link definitions
    MD047: false,

    // Do not judge link wording such as "here"
    MD059: false,

    // Allow any table column style; most tables are not aligned
    MD060: false,

    "relative-links": true
  },
  customRules: [
    relativeLinksRule,
  ],
  files,
  // The relative links rule reads markdown-it's tokens; markdownlint does not bring the parser itself.
  markdownItFactory: () => markdownIt({ html: true }),
});

const violations = Object.entries(results).flatMap(([file, errors]) =>
  errors.map((error) => {
    const detail = error.errorDetail ? ` [${error.errorDetail}]` : "";
    const context = error.errorContext ? ` [Context: "${error.errorContext}"]` : "";
    return `${file}: ${error.lineNumber}: ${error.ruleNames.join("/")} ${error.ruleDescription}${detail}${context}`;
  }),
);

if (violations.length > 0) {
  console.error(violations.join("\n"));
}

process.exit(violations.length > 0 ? 1 : 0);
