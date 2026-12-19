import fs from "node:fs";
import path from "node:path";

// Publish the generated module booklets alongside the static application.
const root = path.resolve("latex/chapters");
let count = 0;
function copyBooklets(directory) {
  for (const entry of fs.readdirSync(directory, { withFileTypes: true })) {
    const source = path.join(directory, entry.name);
    if (entry.isDirectory()) copyBooklets(source);
    else if (entry.name.endsWith("_grayscale.pdf")) {
      const destination = path.join("public/module-pdfs", path.relative(root, source));
      fs.mkdirSync(path.dirname(destination), { recursive: true });
      fs.copyFileSync(source, destination);
      count++;
    }
  }
}
copyBooklets(root);
console.log(`Prepared ${count} module PDFs.`);
