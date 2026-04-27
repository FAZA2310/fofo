const fs = require('fs');
const path = require('path');

const dir = process.cwd();
const files = fs.readdirSync(dir).filter(f => f.endsWith('.html'));

files.forEach(file => {
  const filePath = path.join(dir, file);
  let content = fs.readFileSync(filePath, 'utf8');

  // Change lang and dir
  content = content.replace(/lang="en" dir="ltr"/g, 'lang="ar" dir="rtl"');
  
  // Remove lang switcher
  content = content.replace(/<div class="nav-lang-switcher">[\s\S]*?<\/div>/, '');

  fs.writeFileSync(filePath, content);
  console.log(`Updated ${file}`);
});
