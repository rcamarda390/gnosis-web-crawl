# Model Aliases

Map unknown model names to known ones for accurate pricing.

## The Problem

If you see `$0.00` for some models, the model name reported by your provider does not match any entry in the LiteLLM pricing data. This commonly happens when using a proxy that rewrites model names.

## Usage

```
codeburn model-alias "my-proxy-model" "claude-opus-4-6"
codeburn model-alias --list
codeburn model-alias --remove "my-proxy-model"
```

## How It Works

Aliases are stored in `~/.config/codeburn/config.json` and applied at runtime before pricing lookup. The target name can be:

- Anything in the [LiteLLM model list](https://github.com/BerriAI/litellm/blob/main/model_prices_and_context_window.json)
- A canonical name from the fallback table (e.g. `claude-sonnet-4-6`, `claude-opus-4-5`, `gpt-4o`)

## Precedence

Built-in aliases ship for known proxy model name variants. User-configured aliases take precedence over built-ins.
