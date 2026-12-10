# Storage adapter: Obsidian

The vault is a plain folder of Markdown files, so no plugin is required. You read and write the files directly in the folder the user connected.

## Layout

```
Job applications/
  Daily application playbook.md
  Job sites.md
  Tailoring rules.md
  Application Q&A bank.md
  Experiences.md
  <First name>'s voice.md
  Setup state.md
  Change logs/
    Daily application playbook - Change log.md
    Job sites - Change log.md
    ...
  Applications/
    Applications.base            table view over the notes
    Applications (Dataview).md   fallback view
    <Company> - <Role>/
      <Company> - <Role>.md      front matter plus the two body sections
      <Full name> - Resume - <Company> <Role>.pdf
      <Full name> - Cover Letter - <Company> <Role>.pdf
      Working files/             the tailored editable copies (HTML or .docx) the PDFs were rendered from
  Base documents/                resume and cover letter bases, never edited
```

Setup asks the user to connect the vault folder, or a new subfolder inside it. Never ask for the whole home folder.

File and folder names: remove characters that are not allowed in file names (`\ / : * ? " < > |`) from company and role, and trim to a sensible length. Keep the exact posting title in the `Role` field.

## The eight operations

| Operation | How |
| --- | --- |
| Read a page | Read the Markdown file. |
| Write a page | Write the file. Keep the two notes at the top. Before overwriting, reread the file so a recent edit by the user is not lost. Change only the sections you mean to change. |
| Append to a change log | Append one line to `Change logs/<Page name> - Change log.md`: `- YYYY-MM-DD: <full sentence>`. |
| Create an application | Make the folder `Applications/<Company> - <Role>/` and the note inside it from `templates/application-note.md`. Fields go in YAML front matter. |
| Find duplicates | Search the notes under `Applications/` by `Company` and `Role` in front matter, and by the `Job description` address. Compare `Application date` with the dedupe window. Match company names loosely (ignore case, "Inc.", "Ltd" and similar). |
| Update a field | Edit that front matter key only. Leave the rest of the note untouched. |
| Append a section | Append to the note body. Never rewrite the questions and answers section. It is append only. |
| Attach documents | Save the PDFs in the application's folder and list them in `Documents` as wiki links: `"[[<file name>.pdf]]"`, resume first. If the archive is Google Drive, also add the Drive links. |

## Front matter

Keys match the Applications schema in `phases/02-storage.md` exactly, including capitals and spaces. Rules:

- Quote every text value.
- Dates are `YYYY-MM-DD`, unquoted. An empty date is left empty.
- `Salary given` is a bare number.
- `Documents` is a YAML list.
- `Status`, `Position`, `Work setup` and `Applied via` hold exactly one of the allowed options. The options for `Position` are the target titles on the playbook, plus "Other".

## Table view (Obsidian Bases)

Create `Applications/Applications.base`. Bases is a core Obsidian feature. The file is YAML. If this session can reach the web, check the current format in Obsidian's help (Bases syntax) before writing it, since the format is still changing, and adjust if it differs from this. If it cannot, write it as given:

```yaml
filters:
  and:
    - file.inFolder("Job applications/Applications")
    - file.ext == "md"
    - file.name != "Applications (Dataview)"
views:
  - type: table
    name: All applications
    order:
      - note.Company
      - note.Role
      - note.Status
      - note.Application date
      - note.Position
      - note.Location
      - note.Work setup
      - note.Salary range
      - note.Applied via
      - note.Next action date
      - note.Job description
  - type: table
    name: Needs me
    filters:
      or:
        - note.Status == "Held at Submit"
        - note.Status == "Found"
    order:
      - note.Company
      - note.Role
      - note.Status
      - note.Comments
```

Use the vault-relative path of the Applications folder in `file.inFolder`. If the user connected a subfolder of the vault, ask for or work out the path from the vault root.

After creating it, ask the user to open the file in Obsidian and confirm the table shows. If it does not (an older Obsidian, or a format change), they still have the fallback.

## Fallback view (Dataview)

Also create `Applications/Applications (Dataview).md`. It works if the user has the Dataview community plugin. Without the plugin it shows as a code block and does no harm.

````markdown
# Applications

```dataview
TABLE Role, Status, file.frontmatter["Application date"] AS "Applied", Location, file.frontmatter["Applied via"] AS "Via"
FROM "Job applications/Applications"
WHERE Company
SORT file.frontmatter["Application date"] DESC
```
````

## Write and read test (phase 2)

Write `Job applications/Storage test.md` with today's date and a random word, read it back, compare, then delete only that test file.
