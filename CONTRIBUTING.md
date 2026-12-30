# Contributing to eyverode.github.io

This is a personal portfolio, so its texts, its design and the projects in it are not open to proposals. Corrections are welcome: a typo, a translation, a broken link, something that does not work in your browser or with your screen reader.

## Issues and questions

- **Something is wrong:** [open an issue](https://github.com/eyverode/eyverode.github.io/issues/new) with the address of the page, your browser and a picture.
- **Vulnerabilities** do not go in an issue. Report them in private, as the [security policy](SECURITY.md) explains.

## Building and checking

There is nothing to build. Serve the folder as [Building from source](README.md#building-from-source) explains and open it.

Every route is a copy of `index.html`. Edit that one, and then copy it to the rest:

```sh
cp index.html 404.html
for d in about certificates contact education experience skills p/*; do cp index.html "$d/"; done
```

## Writing the change

- **Two languages.** Each text is there twice, in Spanish (`.es`) and in English (`.en`): change both.
- **One file, no packages and no framework.**
- Look at it in both languages, on a computer and on a phone, and move through it with the keyboard only.

## Pull requests

- **One pull request, one change,** with a title that says what changes, in English.
- Add a picture before and after for anything you can see.

## License

By contributing, you agree that your contribution to the code is licensed under the project's [MIT](LICENSE) license. The texts, the CV, the pictures and each project's brand are not included in it.
