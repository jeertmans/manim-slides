# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/)
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

<!-- start changelog -->

(unreleased)=
## [Unreleased](https://github.com/jeertmans/manim-slides/compare/v5.7.1...HEAD)

(v5.7.1)=
## [v5.7.1](https://github.com/jeertmans/manim-slides/compare/v5.7.0...v5.7.1)

(v5.7.1-fixed)=
### Fixed

- Fixed multiple bugs and documentation typos across the codebase, including
  unsorted segment order and double-dot filenames in `reverse_video_file`,
  `ControlsBackArrows.visibly` renamed to `ControlsBackArrows.visible`,
  `PowerPoint` `left`/`top` zero validation and image width EMU scaling (`9525`),
  `--start-at 0,0` overriding `--sacn`/`--sasn`, `--flush_cache` forwarding to
  `_save_slides`, `sys.argv` restoration on `manimlib` import errors, and
  presenter counter padding.
  [#711](https://github.com/jeertmans/manim-slides/pull/711)
- Fixed rendering with Manim v0.22, which removed the `write_to_movie` and `flush_cache` options, reads `max_files_cached` when the scene is created, and no longer sets `config.output_file` (used by the IPython magic).
  [@Derrekito](https://github.com/Derrekito) [#713](https://github.com/jeertmans/manim-slides/pull/713)

(v5.7.0)=
## [v5.7.0](https://github.com/jeertmans/manim-slides/compare/v5.6.0...v5.7.0)

(v5.7.0-added)=
### Added

- Added support for specifying default values of command-line options in
  configuration files, using the new `[defaults.<command>]` sections, e.g.,
  `[defaults.present]` or `[defaults.convert]`. Defaults are read from a global
  configuration file (e.g., `~/.config/manim-slides/manim-slides.toml` on Linux)
  and from local `.manim-slides.toml` files found in the current directory or
  its parents (closest file wins). Command-line options always take precedence.
  [#535](https://github.com/jeertmans/manim-slides/issues/535)
- Added `firebase_sync.html` template to enable realtime slide syncing via
  Firebase Realtime Database, including a usage guide in the templates
  directory. [@liuktc](https://github.com/liuktc) [#638](https://github.com/jeertmans/manim-slides/pull/638)
- Added support for named built-in templates. Now `manim-slides convert` accepts the template name without the full path. [@liuktc](https://github.com/liuktc) [#638](https://github.com/jeertmans/manim-slides/pull/638)
- Added `wait_between_looping_slides` property to skip the `wait_time_between_slides` pause inside slides created with `next_slide(loop=True)`, avoiding a stutter on every loop repeat. [@zain-asif-dev](https://github.com/zain-asif-dev) [#648](https://github.com/jeertmans/manim-slides/pull/648)
- Added Reveal.js asset caching for offline HTML export. [@saikat709](https://github.com/saikat709) [#645](https://github.com/jeertmans/manim-slides/pull/645)

(v5.7.0-changed)=
### Changed

- **Breaking change**: raised the minimum supported Python version from 3.9 to 3.10.
  [#636](https://github.com/jeertmans/manim-slides/pull/636)

(v5.7.0-chore)=
### Chore

- Migrated static type checking from `mypy` to [`ty`](https://github.com/astral-sh/ty).
  [#636](https://github.com/jeertmans/manim-slides/pull/636)
- Moved the `ty` type-checking hook from pre-commit.ci, which does not allow
  the network access it needs, to a dedicated GitHub Actions job.
  [@Rodbourn](https://github.com/Rodbourn) [#682](https://github.com/jeertmans/manim-slides/pull/682)
- Fixed several grammar issues in the FAQ documentation. [@TianHengZhuang](https://github.com/TianHengZhuang) [#696](https://github.com/jeertmans/manim-slides/pull/696)

(v5.7.0-fixed)=
### Fixed

- Fixed enum-typed HTML config values set via `-c` not being quoted in the output,
  producing a blank presentation, and restored validation of those values.
  [@lapotist](https://github.com/lapotist) [#664](https://github.com/jeertmans/manim-slides/pull/664)
- Fixed presenter looping when reversing multiple slides.
  [@wuerfelfreak](https://github.com/wuerfelfreak) [#665](https://github.com/jeertmans/manim-slides/pull/665)
- Fixed presenter not reversing to previous scene.
  [@wuerfelfreak](https://github.com/wuerfelfreak) [#671](https://github.com/jeertmans/manim-slides/pull/671)
- Fixed `concatenate_video_files` failing on relative input paths and on paths containing single quotes, by writing absolute, properly escaped entries to the concat list file.
  [@Agi-Asi](https://github.com/Agi-Asi) [#673](https://github.com/jeertmans/manim-slides/pull/673)
- Fixed `concatenate_video_files` failing with non monotonous dts and added test. [@wuerfelfreak](https://github.com/wuerfelfreak) [#680](https://github.com/jeertmans/manim-slides/pull/680)
- Fixed animation stuttering when triggering loop termination in a non-interrupting fashion (using `--next-terminates-loop` flag) mid-animation.
  [@melyso](https://github.com/melyso) [#605](https://github.com/jeertmans/manim-slides/pull/605)
- Fixed typo in `RevealTheme` member name where `solarized` was misspelled as `soralized`.
  [@ajlaanayan-crypto](https://github.com/ajlaanayan-crypto) [#692](https://github.com/jeertmans/manim-slides/pull/692)
- Fixed Windows `MAX_PATH` failures when rendering scenes with many animations by truncating the `merge_basenames` hash to 16 hex chars.
  [@aniruddhaadak80](https://github.com/aniruddhaadak80) [#675](https://github.com/jeertmans/manim-slides/pull/675)

(v5.6.0)=
## [v5.6.0](https://github.com/jeertmans/manim-slides/compare/v5.5.4...v5.6.0)

(v5.6.0-added)=
### Added

- Added vertical slide implementation to html exports of presentations. [@DaughterOfSpring](https://github.com/daughterOfSpring) [#602](https://github.com/jeertmans/manim-slides/pull/602)
- Added support for static image in slides with `src` option.
  [@Low-Zi-Hong](https://github.com/Low-Zi-Hong)[#607](https://github.com/jeertmans/manim-slides/pull/607)
- Added option to specify the CDN from which to load RevealJS, and changed the default CDN, see [hakimel/reveal.js#3894](https://github.com/hakimel/reveal.js/issues/3894) for more details.
  [#618](https://github.com/jeertmans/manim-slides/pull/618)

(v5.6.0-chore)=
### Chore

- Changed default RevealJS version to 6.0.1. Updated the templates accordingly, and removed the use of minified versions, as they are no longer provided by the CDN.
  [#618](https://github.com/jeertmans/manim-slides/pull/618)

(v5.6.0-fixed)=
### Fixed

- Fixed missing FFmpeg in Docker/Binder environment causing rendering failures.
  [@alwaysalearner1234](https://github.com/alwaysalearner1234) [#593](https://github.com/jeertmans/manim-slides/pull/593)

(v5.5.4)=
## [v5.5.4](https://github.com/jeertmans/manim-slides/compare/v5.5.3...v5.5.4)

(v5.5.4-chore)=
### Chore

- Added tips for working with large presentations to the documentation.
  [@jdgsmallwood](https://github.com/jdgsmallwood) [#588](https://github.com/jeertmans/manim-slides/pull/588)
- Added new example to the example gallery.
  [@jdgsmallwood](https://github.com/jdgsmallwood) [#589](https://github.com/jeertmans/manim-slides/pull/589)

(v5.5.4-fixed)=
### Fixed

- Fixed compatibility issue with `av>=14` (and thus `manim>=0.19.2`).
  [@SockingPanda](https://github.com/SockingPanda) [#584](https://github.com/jeertmans/manim-slides/pull/584)

(v5.5.3)=
## [v5.5.3](https://github.com/jeertmans/manim-slides/compare/v5.5.2...v5.5.3)

(v5.5.3-changed)=
### Changed

- Sort the scenes alphabetically when listing scenes
  (e.g., when prompting for scenes with `manim-slides present`).
  [@msaadsbr](https://github.com/msaadsbr) [#573](https://github.com/jeertmans/manim-slides/pull/573)

(v5.5.3-chore)=
### Chore

- Update the comparison table in the README.
  [#560](https://github.com/jeertmans/manim-slides/pull/560)
- Update the template in the *Customize your RevealJS slides* section.
  [#565](https://github.com/jeertmans/manim-slides/pull/565)
- Fix spelling mistakes in the `installation.md` regarding Qt backend.
  [@strniko](https://github.com/strniko) [#580](https://github.com/jeertmans/manim-slides/pull/580)

(v5.5.3-fixed)=
### Fixed

- Fixed black videos on macOS (Qt player) by forcing absolute paths for video files.
  [@albertocasagrande](https://github.com/albertocasagrande) [#575](https://github.com/jeertmans/manim-slides/pull/575)
- Pinned `sphinx` to `<9` to avoid breakage with `sphinx-click` and the Sphinx v9 release.
  [#581](https://github.com/jeertmans/manim-slides/pull/581)
- Fixed bug cause when reading files from a path containing special characters.
  [@candreuv](https://github.com/candreuv) [#572](https://github.com/jeertmans/manim-slides/pull/572)

(v5.5.2)=
## [v5.5.2](https://github.com/jeertmans/manim-slides/compare/v5.5.1...v5.5.2)

(v5.5.2-added)=
### Added

- `manim-slides render` now exits with the same return code as the one returned by `manim render` or `manimgl`.
  [@chrjabs](https://github.com/chrjabs) [#545](https://github.com/jeertmans/manim-slides/pull/545)

(v5.5.2-chore)=
### Chore

- Moved `docs` and `tests` extras, as well as `dev-dependencies`,
  inside groups in `dependency-groups`. This could break existing code
  when using one of those extras, but as they were not part of the public API,
  we do not consider this to be a **breaking change**.
  [#542](https://github.com/jeertmans/manim-slides/pull/542)
- Added example in the research section of the gallery.
  [@mmcilree](https://github.com/mmcilree) [#552](https://github.com/jeertmans/manim-slides/pull/552)
- Added example in the school work section of the gallery.
  [@casperalgera](https://github.com/casperalgera) [#556](https://github.com/jeertmans/manim-slides/pull/556)
- Added example in the school work section of the gallery.
  [@amstrdm](https://github.com/amstrdm) [#557](https://github.com/jeertmans/manim-slides/pull/557)
- Fixed some tests that were failing.
  [#550](https://github.com/jeertmans/manim-slides/pull/550)
- Pinned `setuptools<81` for `manimgl` extra, as `setuptools>=81`
  dropped support for its API.
  [#550](https://github.com/jeertmans/manim-slides/pull/550)

(v5.5.2-fixed)=
### Fixed

- Fixed potential import issue of ManimGL, importing `manimlib` will parse `sys.argv`
  to initialize the config, which can lead to surprising behavior when using the library with
  different command line arguments that are not meant to be used by ManimGL.
  [#550](https://github.com/jeertmans/manim-slides/pull/550)

(v5.5.1)=
## [v5.5.1](https://github.com/jeertmans/manim-slides/compare/v5.5.0...v5.5.1)

(v5.5.1-changed)=
### Changed

- HTML template now always includes the *notes* plugin so that the speaker
  view is always available. Previously, it was only included if the slides
  had notes.
  [#538](https://github.com/jeertmans/manim-slides/pull/538)
- Pressing <kbd>SPACE</kbd> key now pauses the slides, instead of skipping it.
  Previously, it was not possible to pause HTML slides, which can be very annoying
  when trying to explain something.
  [#539](https://github.com/jeertmans/manim-slides/pull/539)

(v5.5.0)=
## [v5.5.0](https://github.com/jeertmans/manim-slides/compare/v5.4.2...v5.5.0)

(v5.5.0-added)=
### Added

- Added `max_duration_before_split_reverse` and `num_processes` class variables.
  [#439](https://github.com/jeertmans/manim-slides/pull/439)
- Added `src = ...` filepath argument to allow inserting external
  videos as slides.
  [#526](https://github.com/jeertmans/manim-slides/pull/526)

(v5.5.0-changed)=
### Changed

- Automatically split large video animations into smaller chunks
  for lightweight (and potentially faster) reversed animations generation.
  [#439](https://github.com/jeertmans/manim-slides/pull/439)

(v5.5.0-chore)=
### Chore

- Trimmed whitespaces in HTML template.
  [#443](https://github.com/jeertmans/manim-slides/pull/443)
- Bumped RevealJS' version to 5.2 to allow video playing in speaker view.
  [#536](https://github.com/jeertmans/manim-slides/pull/536)

(v5.4.2)=
## [v5.4.2](https://github.com/jeertmans/manim-slides/compare/v5.4.1...v5.4.2)

(v5.4.2-fixed)=
### Fixed

- Fixed `start_skip_animations` to actually pass argument to ManimCE,
  otherwise video animations were still rendered, just excluded from
  the final output.
  [#524](https://github.com/jeertmans/manim-slides/pull/524)

(v5.4.1)=
## [v5.4.1](https://github.com/jeertmans/manim-slides/compare/v5.4.0...v5.4.1)

(v5.4.1-added)=
### Added

- Added `start_skip_animations` and `stop_skip_animations` methods.
  [#523](https://github.com/jeertmans/manim-slides/pull/523)

(v5.4.0)=
## [v5.4.0](https://github.com/jeertmans/manim-slides/compare/v5.3.1...v5.4.0)

(v5.4.0-added)=
### Added

- Added `skip_animations` compatibility with ManimCE.
  [@Rapsssito](https://github.com/Rapsssito) [#516](https://github.com/jeertmans/manim-slides/pull/516)

(v5.4.0-chore)=
### Chore

- Bumped Manim to `>=0.19`, as it fixed OpenGL renderer issue.
  [#522](https://github.com/jeertmans/manim-slides/pull/522)

(v5.4.0-fixed)=
### Fixed

- Fixed OpenGL renderer having no partial movie files with Manim bindings.
  [#522](https://github.com/jeertmans/manim-slides/pull/522)
- Fixed `ConvertExample` example as `manim>=0.19` changed the `Code` class.
  [#522](https://github.com/jeertmans/manim-slides/pull/522)

(v5.3.1)=
## [v5.3.1](https://github.com/jeertmans/manim-slides/compare/v5.3.0...v5.3.1)

(v5.3.1-fixed)=
### Fixed

- Fixed HTML template to avoid missing slides when exporting with `--one-file`.
  [@Rapsssito](https://github.com/Rapsssito) [#515](https://github.com/jeertmans/manim-slides/pull/515)

(v5.3.0)=
## [v5.3.0](https://github.com/jeertmans/manim-slides/compare/v5.2.0...v5.3.0)

(v5.3.0-added)=
### Added

- Added CSS and JS inline for `manim-slides convert` if `--offline`
  and `--one-file` (`-cone_file`) are used for HTML output.
  [@Rapsssito](https://github.com/Rapsssito) [#505](https://github.com/jeertmans/manim-slides/pull/505)

(v5.3.0-changed)=
### Changed

- Deprecate `-cdata_uri` in favor of `-cone_file` for `manim-slides convert`.
  [@Rapsssito](https://github.com/Rapsssito) [#505](https://github.com/jeertmans/manim-slides/pull/505)
- Changed template to avoid micro-stuttering with `--one-file` in HTML presentation.
  [@Rapsssito](https://github.com/Rapsssito) [#508](https://github.com/jeertmans/manim-slides/pull/508)

(v5.2.0)=
## [v5.2.0](https://github.com/jeertmans/manim-slides/compare/v5.1.10...v5.2.0)

(v5.2.0-changed)=
### Changed

- The info window is now only shown in presentations when there
  are multiple monitors. However, the `--show-info-window` option
  was added to `manim-slides present` to force the info window.
  When there are multiple monitors, the info window will no longer
  be on the same monitor as the main window, unless overridden.
  [@taibeled](https://github.com/taibeled)
  [#482](https://github.com/jeertmans/manim-slides/pull/482)

(v5.2.0-chore)=
### Chore

- Bumped ManimGL to `>=1.7.1`, to remove conflicting dependencies
  with Manim's.
  [#499](https://github.com/jeertmans/manim-slides/pull/499)

- Bumped ManimGL to `>=1.7.2`, to remove `pyrr` from dependencies,
  and to avoid complex code for supporting both `1.7.1` and `>=1.7.2`,
  as the latter includes many breaking changes.
  [#506](https://github.com/jeertmans/manim-slides/pull/506)

(v5.1.10)=
## [v5.1.10](https://github.com/jeertmans/manim-slides/compare/v5.1.9...v5.1.10)

(v5.1.10-added)=
### Added

- Added `--offline` option to `manim-slides convert` for offline
  HTML presentations.
  [#440](https://github.com/jeertmans/manim-slides/pull/440)
- Added documentation to config option to `manim-slides convert`
  when using `--show-config`.
  [#485](https://github.com/jeertmans/manim-slides/pull/485)

(v5.1.10-changed)=
### Changed

- Allow multiple slide reverses by going backward [@taibeled](https://github.com/taibeled).
  [#488](https://github.com/jeertmans/manim-slides/pull/488)

(v5.1.10-fixed)=
### Fixed

- Fixed PyAV issue by pinning its version to `<14`.
  A future release will contain a fix that supports both `av>=14`
  and `av<14`, as their syntax differ, but the former doesn't
  provide binary wheels for Python 3.9.
  [#494](https://github.com/jeertmans/manim-slides/pull/494)
- Fixed blank web page when converting multiple slides into HTML.
  [#497](https://github.com/jeertmans/manim-slides/pull/497)

(v5.1.9)=
## [v5.1.9](https://github.com/jeertmans/manim-slides/compare/v5.1.8...v5.1.9)

(v5.1.9-fixed)=
## Chore

- Fixed failing docker builds.
  [#481](https://github.com/jeertmans/manim-slides/pull/481)

(v5.1.8)=
## [v5.1.8](https://github.com/jeertmans/manim-slides/compare/v5.1.7...v5.1.8)

(v5.1.8-added)=
### Added

- Added `manim-slides checkhealth` command to easily obtain important information
  for debug purposes.
  [#458](https://github.com/jeertmans/manim-slides/pull/458)
- Added support for `disable_caching` and `flush_cache` options from Manim, and
  also the possibility to configure them through class options.
  [#452](https://github.com/jeertmans/manim-slides/pull/452)
- Added `--to=zip` convert format to generate an archive with HTML output
  and asset files.
  [#470](https://github.com/jeertmans/manim-slides/pull/470)

(v5.1.8-chore)=
### Chore

- Pinned `rtoml==0.9.0` on Windows platforms,
  see [#398](https://github.com/jeertmans/manim-slides/pull/398),
  until
  [samuelcolvin/rtoml#74](https://github.com/samuelcolvin/rtoml/issues/74)
  is solved.
  [#432](https://github.com/jeertmans/manim-slides/pull/432)
- Removed an old validation check that prevented setting `loop=True` with
  `auto_next=True` on `next_slide()`
  [#445](https://github.com/jeertmans/manim-slides/pull/445)
- Improved (and fixed) tests for Manim(GL), bumped minimal ManimCE version,
  improved coverage, and override dependency conflicts.
  [#447](https://github.com/jeertmans/manim-slides/pull/447)
- Improved issue templates.
  [#456](https://github.com/jeertmans/manim-slides/pull/456)
- Enhanced the error message when the slides folder does not exist.
  [#462](https://github.com/jeertmans/manim-slides/pull/462)
- Fixed deprecation warnings.
  [#467](https://github.com/jeertmans/manim-slides/pull/467)
- Documented potential fix for PPTX issue.
  [#475](https://github.com/jeertmans/manim-slides/pull/475)
- Changed project manager from Rye to uv.
  [#476](https://github.com/jeertmans/manim-slides/pull/476)

(v5.1.8-fixed)=
### Fixed

- Fix combining assets from multiple scenes to avoid filename collision.
  [#429](https://github.com/jeertmans/manim-slides/pull/429)
- Fixed whitespace issue in default RevealJS template.
  [#442](https://github.com/jeertmans/manim-slides/pull/442)
- Fixed black screen issue on recent Qt versions and device loss detected,
  thanks to [@taibeled](https://github.com/taibeled)!
  [#465](https://github.com/jeertmans/manim-slides/pull/465)

(v5.1.8-removed)=
### Removed

- Removed `full-gl` extra, because it does not make sense to ship both
  `manimgl` and `manim` together.
  [#447](https://github.com/jeertmans/manim-slides/pull/447)

(v5.1.7)=
## [v5.1.7](https://github.com/jeertmans/manim-slides/compare/v5.1.6...v5.1.7)

(v5.1.7-chore)=
### Chore

- Improved the CI for bumping the version and README rendering on PyPI.
  [#425](https://github.com/jeertmans/manim-slides/pull/425)

(v5.1.6)=
## [v5.1.6](https://github.com/jeertmans/manim-slides/compare/v5.1.5...v5.1.6)

(v5.1.6-added)=
### Added

- Added options to skip the Manim Slides Sphinx directive.
  [#423](https://github.com/jeertmans/manim-slides/pull/423)

(v5.1.6-chore)=
### Chore

- Added an examples gallery.
  [#422](https://github.com/jeertmans/manim-slides/pull/422)

(v5.1.5)=
## [v5.1.5](https://github.com/jeertmans/manim-slides/compare/v5.1.4...v5.1.5)

(v5.1.5-chore)=
### Chore

- Added CI for broken HTML links and fixed, plus spell checking.
  [#417](https://github.com/jeertmans/manim-slides/pull/417)
- Create FAQ page and clear FAQ from README.md.
  [#418](https://github.com/jeertmans/manim-slides/pull/418)
- Used Rye instead of PDM for faster development.
  [#420](https://github.com/jeertmans/manim-slides/pull/420)

(v5.1.5-fixed)=
### Fixed

- Fixed broken `--show-config` command.
  [#419](https://github.com/jeertmans/manim-slides/pull/419)

(v5.1.4)=
## [v5.1.4](https://github.com/jeertmans/manim-slides/compare/v5.1.3...v5.1.4)

(v5.1.4-added)=
### Added

- Added audio output to `manim-slides present`.
  [#382](https://github.com/jeertmans/manim-slides/pull/382)

(v5.1.4-changed)=
### Changed

- Added `--info-window-screen` option and change `--screen-number`
  to not move the info window.
  [#389](https://github.com/jeertmans/manim-slides/pull/389)

(v5.1.4-chore)=
### Chore

- Created a favicon for the website/documentation.
  [#399](https://github.com/jeertmans/manim-slides/pull/399)
- Documented the Nixpkg installation.
  [#404](https://github.com/jeertmans/manim-slides/pull/404 )
- Updated the default RevealJS version to 5.1.0.
  [#412](https://github.com/jeertmans/manim-slides/pull/412)
- Removed the `opencv-python` dependency.
  [#415](https://github.com/jeertmans/manim-slides/pull/415)

(v5.1.4-fixed)=
### Fixed

- Fixed the retrieval of `background_color` with ManimCE.
  [#414](https://github.com/jeertmans/manim-slides/pull/414)
- Fixed #390 issue caused by empty media created by ManimCE.
  [#416](https://github.com/jeertmans/manim-slides/pull/416)

(v5.1.3)=
## [v5.1.3](https://github.com/jeertmans/manim-slides/compare/v5.1.2...v5.1.3)

(v5.1.3-chore)=
### Chore

- Fix link in documentation.
  [#368](https://github.com/jeertmans/manim-slides/pull/368)

- Warn users if not using recommended Qt bindings.
  [#373](https://github.com/jeertmans/manim-slides/pull/373)

(v5.1.2)=
## [v5.1.2](https://github.com/jeertmans/manim-slides/compare/v5.1.1...v5.1.2)

(v5.1.2-chore)=
### Chore

- Fix ReadTheDocs version flyout in iframes.
  [#367](https://github.com/jeertmans/manim-slides/pull/367)

(v5.1.1)=
## [v5.1.1](https://github.com/jeertmans/manim-slides/compare/v5.1.0...v5.1.1)

(v5.1.1-chore)=
### Chore

- Move documentation to ReadTheDocs for better versioning.
  [#365](https://github.com/jeertmans/manim-slides/pull/365)

(v5.1)=
## [v5.1](https://github.com/jeertmans/manim-slides/compare/v5.0.0...v5.1.0)

(v5.1-added)=
### Added

- Added the `--hide-info-window` option to `manim-slides present`.
  [#313](https://github.com/jeertmans/manim-slides/pull/313)
- Added the `manim-slides render` command
  to render slides using correct Manim installation.
  [#317](https://github.com/jeertmans/manim-slides/pull/317)
- Added the `playback-rate` and `reversed-playback-rate` options
  to slide config.
  [#320](https://github.com/jeertmans/manim-slides/pull/320)
- Added the speaker notes option.
  [#322](https://github.com/jeertmans/manim-slides/pull/322)
- Added `auto` option for conversion format, which is the default.
  This is somewhat a **breaking change**, but changes to the CLI
  API are not considered to be very important.
  [#325](https://github.com/jeertmans/manim-slides/pull/325)
- Added `return_animation` option to slide animations `self.wipe`
  and `self.zoom`.
  [#331](https://github.com/jeertmans/manim-slides/pull/331)
- Created a Docker image, published on GitHub.
  [#355](https://github.com/jeertmans/manim-slides/pull/355)
- Added `:template:` and `:config_options` options to
  the Sphinx directive.
  [#357](https://github.com/jeertmans/manim-slides/pull/357)

(v5.1-modified)=
### Modified

- Modified the internal logic to simplify adding configuration options.
  [#321](https://github.com/jeertmans/manim-slides/pull/321)
- Remove `reversed` file assets when exporting to HTML, as it was not used.
  [#336](https://github.com/jeertmans/manim-slides/pull/336)

(v5.1-chore)=
### Chore

- Removed subrocess calls to FFmpeg with direct `libav` bindings using
  the `av` Python module. This should enhance rendering speed and security.
  [#335](https://github.com/jeertmans/manim-slides/pull/335)
- Changed build backend to PDM and reflected on docs.
  [#354](https://github.com/jeertmans/manim-slides/pull/354)
- Dropped Python 3.8 support.
  [#350](https://github.com/jeertmans/manim-slides/pull/350)
- Made Qt backend optional and support PyQt6 too.
  [#350](https://github.com/jeertmans/manim-slides/pull/350)
- Documentated how to create and use a custom HTML template.
  [#357](https://github.com/jeertmans/manim-slides/pull/357)

## [v5](https://github.com/jeertmans/manim-slides/compare/v4.16.0...v5.0.0)

Prior to v5, there was no real CHANGELOG other than the GitHub releases,
with most of the content automatically generated by GitHub from merged
pull requests.

In an effort to better document changes, this CHANGELOG document is now created.

(v5-added)=
### Added

- Added the following option aliases to `manim-slides present`:
  `-F` and `--full-screen` for `fullscreen`,
  `-H` for `--hide-mouse`,
  and `-S` for `--screen-number`.
  [#243](https://github.com/jeertmans/manim-slides/pull/243)
- Added a full screen key binding (defaults to <kbd>F</kbd>) in the
  presenter.
  [#243](https://github.com/jeertmans/manim-slides/pull/243)
- Added support for including code from a file in Manim Slides
  Sphinx directive.
  [#261](https://github.com/jeertmans/manim-slides/pull/261)
- Added the `manim_slides.slide.animation` module and created the
  `Wipe` and `Zoom` classes, that return a new animation.
  [#285](https://github.com/jeertmans/manim-slides/pull/285)
- Added two environ variables, `MANIM_API` and `FORCE_MANIM_API`,
  to specify the `MANIM_API` to be used: `manim` and `manimce` will
  import `manim`, while `manimgl` and `manimlib` will import `manimlib`.
  If one of the two APIs is already imported, use `FORCE_MANIM_API=1` to
  override this.
  [#285](https://github.com/jeertmans/manim-slides/pull/285)
- Added a working `ThreeDSlide` class compatible with `manimlib`.
  [#285](https://github.com/jeertmans/manim-slides/pull/285)
- Added `loop` option to `Slide`'s `next_slide` method.
  Calling `next_slide` will never fail anymore.
  [#294](https://github.com/jeertmans/manim-slides/pull/294)
- Added `Slide.next_section` for compatibility with `manim`'s
  `Scene.next_section` method.
  [#295](https://github.com/jeertmans/manim-slides/pull/295)
- Added `--next-terminates-loop` option to `manim-slides present` for turn a
  looping slide into a normal one, so that it ends nicely. This is useful to
  have a smooth transition with the next slide.
  [#299](https://github.com/jeertmans/manim-slides/pull/299)
- Added `--playback-rate` option to `manim-slides present` for testing purposes.
  [#300](https://github.com/jeertmans/manim-slides/pull/300)
- Added `auto_next` option to `Slide`'s `next_slide` method to automatically
  play the next slide upon terminating. Supported by `present` and
  `convert --to=html` commands.
  [#304](https://github.com/jeertmans/manim-slides/pull/304)

(v5-changed)=
### Changed

- Automatically concatenate all animations from a slide into one.
  This is a **breaking change** because the config file format is
  different from the previous one. For migration help, see associated PR.
  [#242](https://github.com/jeertmans/manim-slides/pull/242)
- Changed the player interface to only use PySide6, and not a combination of
  PySide6 and OpenCV. A few features have been removed (see removed section),
  but the new player should be much easier to maintain and more performant,
  than its predecessor.
  [#243](https://github.com/jeertmans/manim-slides/pull/243)
- Changed the slide config format to exclude unnecessary information.
  `StypeType` is removed in favor to one boolean `loop` field. This is
  a **breaking change** and one should re-render the slides to apply changes.
  [#243](https://github.com/jeertmans/manim-slides/pull/243)
- Renamed key bindings in the config. This is a **breaking change** and one
  should either manually rename them (see list below) or re-init a config.
  List of changes: `CONTINUE` to `NEXT`, `BACK` to `PREVIOUS`, and
  `REWIND` to `REPLAY`.
  [#243](https://github.com/jeertmans/manim-slides/pull/243)
- Conversion to HTML now uses Jinja2 templating. The template file has
  been modified accordingly, and old templates will not work anymore.
  This is a **breaking change**.
  [#271](https://github.com/jeertmans/manim-slides/pull/271)
- Bumped RevealJS' default version to v4.6.1, and added three new themes.
  [#272](https://github.com/jeertmans/manim-slides/pull/272)
- Changed the logger such that `make_logger` is called at module import,
  and we do not use Manim's logger anymore.
  [#285](https://github.com/jeertmans/manim-slides/pull/285)
- Changed `Slide.wipe` and `Slide.zoom` to automatically call `self.play`.
  This is a **breaking change** as calling `self.play(self.wipe(...))` now
  raises an error (because `None` is not an animation).
  [#285](https://github.com/jeertmans/manim-slides/pull/285)
- Changed the `manim_slides.slide` module to contain submodules, i.e.,
  `slide.manim`, `slide.manimlib`, `slide.animation`.
  Only `slide.animation` is part of the public API.
  Rules for choosing the Manim API (either `manim` or `manimlib`) has changed,
  and defaults to the currently imported module, with a preference for `manim`.
  [#285](https://github.com/jeertmans/manim-slides/pull/285)

(v5-fixed)=
### Fixed

- Patched enums in `manim_slides/convert.py` to correctly call `str`'s
  `__str__` method, and not the `Enum` one.
  This bug was discovered by
  [@alexanderskulikov](https://github.com/alexanderskulikov) in
  [#253](https://github.com/jeertmans/manim-slides/discussions/253), caused by
  Python 3.11's change in how `Enum` work.
  [#257](https://github.com/jeertmans/manim-slides/pull/257).
- Fixed potential non-existing parent path issue in
  `manim convert`'s destination path.
  [#262](https://github.com/jeertmans/manim-slides/pull/262)

(v5-removed)=
### Removed

- Removed `--start-at-animation-number` option from `manim-slides present`.
  [#242](https://github.com/jeertmans/manim-slides/pull/242)
- Removed the following options from `manim-slides present`:
  `--resolution`, `--record-to`, `--resize-mode`, and `--background-color`.
  [#243](https://github.com/jeertmans/manim-slides/pull/243)
- Removed `PERF` verbosity level because not used anymore.
  [#245](https://github.com/jeertmans/manim-slides/pull/245)
- Remove `Slide`'s method `start_loop` and `self.end_loop`
  in favor to `self.next_slide(loop=True)`.
  This is a **breaking change**.
  [#294](https://github.com/jeertmans/manim-slides/pull/294)

<!-- end changelog -->
