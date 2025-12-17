# Quickstart Guide: Physical AI and Humanoid Robotics Book

## Prerequisites

- Node.js (v18 or higher)
- npm or yarn package manager
- Git
- A text editor or IDE

## Setup Instructions

1. **Clone or create the repository:**
   ```bash
   git clone https://github.com/your-username/docusaurus-book.git
   cd docusaurus-book
   ```

2. **Install dependencies:**
   ```bash
   npm install
   # or
   yarn install
   ```

3. **Start the development server:**
   ```bash
   npm start
   # or
   yarn start
   ```
   
   This command starts a local development server and opens the application in your browser. Most changes are reflected live without having to restart the server.

4. **Open the source code and start editing!**
   
   The main content files are located in the `docs/` directory. Each chapter is in its own subdirectory containing lesson files.

## Project Structure

```
docusaurus-book/
├── blog/                 # Blog posts (optional)
├── docs/                 # Main book content
│   ├── intro.md          # Introduction page
│   ├── chapter-1/        # Chapter 1 directory
│   │   ├── lesson-1.md   # Lesson 1 of Chapter 1
│   │   ├── lesson-2.md   # Lesson 2 of Chapter 1
│   │   └── lesson-3.md   # Lesson 3 of Chapter 1
│   └── ...               # Additional chapters
├── src/
│   ├── components/       # Custom React components
│   ├── css/              # Custom styles
│   └── pages/            # Additional custom pages
├── static/               # Static assets (images, code examples)
├── docusaurus.config.js  # Site configuration
├── package.json          # Project dependencies
├── sidebars.js           # Navigation structure
└── README.md             # Project overview
```

## Adding New Content

### Creating a New Lesson

1. Create a new Markdown file in the appropriate chapter directory:
   ```
   docs/chapter-1/lesson-4.md
   ```

2. Add the necessary frontmatter:
   ```markdown
   ---
   title: Lesson Title
   sidebar_position: 4
   description: Brief description of the lesson
   ---
   ```

3. Write your lesson content using Markdown syntax, including:
   - Learning objectives
   - Theory explanations
   - Code examples (using triple backticks)
   - Diagrams and images
   - Hands-on exercises
   - Summary

### Adding Code Examples

Place downloadable code examples in the `/static/code/` directory and link to them in lessons using:
```markdown
[Download Example Code](/code/chapter-1/lesson-1-example.zip)
```

### Adding Images

Place images in the `/static/img/` directory and reference them in Markdown:
```markdown
![Alt text for image](/img/image-name.png)
```

## Building for Production

1. **Build the static files:**
   ```bash
   npm run build
   # or
   yarn build
   ```

2. **Preview the build locally:**
   ```bash
   npm run serve
   # or
   yarn serve
   ```

## Key Docusaurus Features for This Book

- **Code Syntax Highlighting**: Docusaurus will automatically highlight code blocks based on the language specified
- **Math Equations**: Use `$...$` for inline math and `$$...$$` for block math
- **Diagrams**: Support for Mermaid diagrams using the `@docusaurus/plugin-content-docs` plugin
- **Versioning**: Built-in support to maintain multiple versions of the book
- **Search**: Algolia-powered search across all content
- **Mobile Responsive**: Design automatically adapts to different screen sizes

## Customization

- Modify the site configuration in `docusaurus.config.js`
- Adjust navigation in `sidebars.js`
- Add custom styles in `src/css/custom.css`
- Create custom components in `src/components/`

## Deployment

The build output is in the `build/` directory. You can deploy this to any static hosting service such as:

- GitHub Pages
- Netlify
- Vercel
- AWS S3
- Any other static hosting platform