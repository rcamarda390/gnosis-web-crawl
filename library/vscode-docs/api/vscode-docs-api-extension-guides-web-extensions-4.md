---
title: "Web Extensions: Webpack configuration (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/web-extensions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Web Extensions: Webpack configuration (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-web-extensions.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-web-extensions-3.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-web-extensions-5.md
---

# Web Extensions

> Source: https://code.visualstudio.com/api/extension-guides/web-extensions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Web Extensions: Webpack configuration (cont. 1).

## Webpack configuration (cont. 1)

```js
const path = require('path');
const webpack = require('webpack');

/** @typedef {import('webpack').Configuration} WebpackConfig **/
/** @type WebpackConfig */
const webExtensionConfig = {
  mode: 'none', // this leaves the source code as close as possible to the original (when packaging we set this to 'production')
  target: 'webworker', // extensions run in a webworker context
  entry: {
    'extension': './src/web/extension.ts', // source of the web extension main file
    'test/suite/index': './src/web/test/suite/index.ts' // source of the web extension test runner
  },
  output: {
    filename: '[name].js',
    path: path.join(__dirname, './dist/web'),
    libraryTarget: 'commonjs',
    devtoolModuleFilenameTemplate: '../../[resource-path]'
  },
  resolve: {
    mainFields: ['browser', 'module', 'main'], // look for `browser` entry point in imported node modules
    extensions: ['.ts', '.js'], // support ts-files and js-files
    alias: {
      // provides alternate implementation for node module and source files
    },
    fallback: {
      // Webpack 5 no longer polyfills Node.js core modules automatically.
      // see https://webpack.js.org/configuration/resolve/#resolvefallback
      // for the list of Node.js core module polyfills.
      'assert': require.resolve('assert')
    }
  },
  module: {
    rules: [{
      test: /\.ts$/,
      exclude: /node_modules/,
      use: [{
          loader: 'ts-loader'
      }]
    }]
  },
  plugins: [
    new webpack.ProvidePlugin({
      process: 'process/browser', // provide a shim for the global `process` variable
    }),
  ],
  externals: {
    'vscode': 'commonjs vscode', // ignored because it doesn't exist
  },
  performance: {
    hints: false
  },
  devtool: 'nosources-source-map' // create a source map that points to the original source file
};
module.exports = [webExtensionConfig];
```

Some important fields of webpack.config.js are:

## Webpack configuration (cont. 2)

* The entry field contains the main entry point into your extension and test suite.
  * You may need to adjust this path to appropriately point to the entry point of your extension.
  * For an existing extension, you can start by pointing this path to the file you're using currently for main of your package.json.
  * If you do not want to package your tests, you can omit the test suite field.
* The output field indicates where the compiled file will be located.
  * [name] will be replaced by the key used in entry. So in the generated config file, it will produce dist/web/extension.js and dist/web/test/suite/index.js.
* The target field indicates which type of environment the compiled JavaScript file will run. For web extensions, you want this to be webworker.
* The resolve field contains the ability to add aliases and fallbacks for node libraries that don't work in the browser.
  * If you're using a library like path, you can specify how to resolve path in a web compiled context. For instance, you can point to a file in the project that defines path with path: path.resolve(__dirname, 'src/my-path-implementation-for-web.js'). Or you can use the Browserify node packaged version of the library called path-browserify and specify path: require.resolve('path-browserify').
  * See [webpack resolve.fallback](https://webpack.js.org/configuration/resolve/#resolvefallback) for the list of Node.js core module polyfills.
* The plugins section uses the [DefinePlugin plugin](https://webpack.js.org/plugins/define-plugin/) to polyfill globals such as the process Node.js global.
