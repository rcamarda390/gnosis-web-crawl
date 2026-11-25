---
title: "CSS, SCSS and Less: Step 3: Run the gulp default task"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/css.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use CSS, SCSS and Less: Step 3: Run the gulp default task."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-css.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-css-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-css-5.md
---

# CSS, SCSS and Less

> Source: https://code.visualstudio.com/docs/languages/css.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CSS, SCSS and Less: Step 3: Run the gulp default task.

## Step 3: Run the gulp default task

To complete the tasks integration with VS Code, we will need to modify the task configuration from before to run the default Gulp task we just created. You can either delete the tasks.json file or empty it only keeping the "version": "2.0.0" property. Now execute Run Task from the global Terminal menu. Observe that you are presented with a picker listing the tasks defined in the gulp file. Select gulp: default to start the task. We allow you to scan the output for compile problems. Depending on the compiler, select an appropriate entry in the list to scan the tool output for errors and warnings. If you don't want to scan the output, select Never scan the build output from the presented list. At this point, if you create and/or modify Less or SASS files, you see the respective CSS files generated and/or changes reflected on save. You can also enable [Auto Save](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md) to make things even more streamlined.

If you want to make the gulp: default task the default build task executed when pressing kb(workbench.action.tasks.build) run Configure Default Build Task from the global Terminal menu and select gulp: default from the presented list.

## Step 4: Terminate the gulp default Task

The gulp: default task runs in the background and watches for file changes to Sass/Less files. If you want to stop the task, you can use the Terminate Task from the global Terminal menu.

## Customizing CSS, SCSS and Less Settings

You can configure the following lint warnings as [User and Workspace Settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

The validate setting allows you turn off the built-in validation. You would do this if you rather use a different linter.

Id|Description|Default
---|------------|----
css.validate | Enables or disables all css validations | true
less.validate | Enables or disables all less validations | true
scss.validate | Enables or disables all scss validations | true

To configure an option for CSS, use css.lint. as the prefix to the id; for SCSS and Less, use scss.lint. and less.lint..

Set a setting to warning or error if you want to enable lint checking, use ignore to disable it. Lint checks are performed as you type.

## Customizing CSS, SCSS and Less Settings (cont. 1)

Id|Description|Default
---|------------|----
validate | Enables or disables all validations | true
compatibleVendorPrefixes | When using a property with a vendor-specific prefix (for example -webkit-transition), make sure to also include all other vendor-specific properties e.g. -moz-transition, -ms-transition and -o-transition | ignore
vendorPrefix | When using a property with a vendor-specific prefix for example -webkit-transition, make sure to also include the standard property if it exists e.g. transition | warning
duplicateProperties | Warn about duplicate properties in the same ruleset | ignore
emptyRules | Warn about empty rulesets | warning
importStatement | Warn about using an import statement as import statements are loaded sequentially which has a negative impact on web page performance | ignore
boxModel | Do not use width or height when using padding or border | ignore
universalSelector | Warn when using the universal selector * as it is known to be slow and should be avoided | ignore
zeroUnits | Warn when having zero with a unit e.g. 0em as zero does not need a unit. | ignore
fontFaceProperties | Warn when using @font-face rule without defining a src and font-family property | warning
hexColorLength | Warn when using hex numbers that don't consist of three or six hex numbers | error
argumentsInColorFunction | Warn when an invalid number of parameters in color functions e.g. rgb | error
unknownProperties | Warn when using an unknown property | warning
ieHack | Warn when using an IE hack *propertyName or _propertyName | ignore
unknownVendorSpecificProperties | Warn when using an unknown vendor-specific property | ignore
propertyIgnoredDueToDisplay | Warn when using a property that is ignored due to the display. For example, with display: inline, the width, height, margin-top, margin-bottom, and float properties have no effect. | warning
