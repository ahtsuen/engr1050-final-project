# ENGR 1050 final project template

A three-page project website you can copy, fill in, and publish for free with GitHub Pages. It's laid out to match the [final project rubric](https://natrask.github.io/engr1050-fall2026/NewMaterial/FinalProject/rubric.html):

| Page | File | What goes on it |
|---|---|---|
| 1. Overview | `index.html` | Two bullets: your goal and what you achieved |
| 2. Demonstration of components | `components.html` | Each component: what it is, plus photos and video of it working |
| 3. Final demo | `demo.html` | What the final demo should do, plus video of it doing it |

**See the finished example:** <https://natrask.github.io/engr1050-project-template/>

The example is "Team Hover", built from the helicopter labs in class. Replace its content with yours.

## Make your own copy (about 5 minutes)

One person in your group does this.

1. At the top of this page, click **Use this template** → **Create a new repository**.
2. **Owner:** your own GitHub username. **Repository name:** something short with no spaces, like `engr1050-final-project`. Choose **Public**, then click **Create repository**.
3. In your new repository, go to **Settings** → **Pages**. Under **Build and deployment**, set **Source** to **Deploy from a branch**, set **Branch** to `main` and `/ (root)`, and click **Save**.
4. Wait a minute or two, then refresh the Pages settings. A box appears saying **Your site is live at** followed by your address, for example `https://yourname.github.io/engr1050-final-project/`.
5. Go to **Settings** → **Collaborators** → **Add people** and add your teammates so they can edit too.

## What's in here

```
index.html        Page 1: overview
components.html   Page 2: one section per component
demo.html         Page 3: final demo
style.css         The whole look of the site. The THEME block at the top sets colors and fonts.
media/            Photos and videos
code/             Your code files, linked from the pages
```

The site is plain HTML and CSS: no frameworks, no build step, nothing to install. You can edit everything in the browser. Open a file on GitHub and click the pencil icon, or press `.` on the repository page to open a full editor in your browser.

## Make it yours

- [ ] Replace **Team Hover** everywhere it appears: the `<title>`, the header, and the footer on each page.
- [ ] **index.html:** project name, one-sentence pitch, your best photo, the two summary bullets, the system steps, specs, and team.
- [ ] **components.html:** one `<article class="component">` per component. To add one, copy a whole article and edit it; delete the ones you don't need. Update the table at the top to match.
- [ ] **demo.html:** your final video, what the demo shows, build steps, code, results, and next steps.
- [ ] **Videos:** each dashed placeholder has a comment right above it with the exact line to paste in. Upload `.mp4` files to `media/` (the browser upload takes files up to 25 MB, about a minute of phone video), or upload to YouTube as **Unlisted** and paste its **Share → Embed** code inside `<div class="video"> ... </div>`.
- [ ] **Code on the page:** inside `<pre><code>`, write `<` as `&lt;`, `>` as `&gt;`, and `&` as `&amp;`, or the browser will treat your code as HTML.
- [ ] Search every file for `EDIT` and `TODO` before you submit.
- [ ] Delete example photos and code you aren't using from `media/` and `code/`.

Want help from an AI model? Read the course guide [Using an LLM to adapt your project website](https://natrask.github.io/engr1050-fall2026/NewMaterial/FinalProject/llm_guide.html). It has copy-paste prompts that work with free models.

## Before you publish

- **Your site is public.** Anyone on the internet can see it. If you'd like to stay anonymous, list your group name only, like the example does, and check your photos and videos for faces, names, and screens with personal information.
- Open every page on a phone and on a laptop. Check that every photo loads, every video plays, and every link works.
- Submit the link to your **live site** (the `github.io` address), not the repository.

## Credits

Example photos and lab code: ENGR 1050, University of Pennsylvania. Fonts: [Inter](https://rsms.me/inter/) and [JetBrains Mono](https://www.jetbrains.com/lp/mono/) (SIL Open Font License), served by Google Fonts. Code highlighting: [Prism](https://prismjs.com/) (MIT License).
