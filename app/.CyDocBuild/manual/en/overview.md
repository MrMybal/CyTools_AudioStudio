---
id: overview
title: CyTools_AudioStudio
description: Edit multitrack audio, apply effects and supported plugins, and render sessions. Dedicated workspaces also generate sound effects, music and voices through the installed backends.
section: Guide
order: 0
previous:
next: installation#start
revision: cc2c400dcc8ee629
---

Edit multitrack audio, apply effects and supported plugins, and render sessions. Dedicated workspaces also generate sound effects, music and voices through the installed backends.

## Getting started {#getting-started}

Work through this sequence with a short or disposable example before running a large job.

```steps
{"items": [{"title": "Choose a workspace", "body": "Open the editor and import audio, or choose a sound, music or voice generation workspace.", "result": "The editor shows your audio, or the generation workspace shows its input form."}, {"title": "Set up the processing", "body": "Set the processing or generation parameters. Install only the backend and model needed for the chosen operation.", "result": "The selected effect, workflow or model is visible before you run the operation.", "troubleshooting": "Check the backend in **Installation** if the selected generator requires a model."}, {"title": "Preview and render", "body": "Preview the result, then render or export it. Keep effect tails when rendering a session, and use saved workflows or voice presets for repeatable work.", "result": "The rendered file can be reviewed outside the session."}]}
```

```diagram
{"type": "flow", "title": "First workflow", "description": "See what comes before the first result.", "nodes": [{"id": "step-1", "label": "Choose a workspace", "x": 0, "y": 0}, {"id": "step-2", "label": "Set up the processing", "x": 285, "y": 0}, {"id": "step-3", "label": "Preview and render", "x": 570, "y": 0}], "edges": [{"from": "step-1", "to": "step-2"}, {"from": "step-2", "to": "step-3"}]}
```

[Read the user guide](doc:guide-lisez-moi).

## Choose a topic {#topics}

- [Installation and models](doc:installation)
- [Settings and saved configurations](doc:settings)
- [Troubleshooting](doc:troubleshooting)
- [Automation and API](doc:operations)
