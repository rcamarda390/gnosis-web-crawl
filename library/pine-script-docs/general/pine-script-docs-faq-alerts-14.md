---
title: "Alerts: How can I send alerts to Discord? (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/alerts
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Alerts: How can I send alerts to Discord? (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-alerts.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-alerts-13.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-alerts-15.md
---

# Alerts

> Source: https://www.tradingview.com/pine-script-docs/faq/alerts · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Alerts: How can I send alerts to Discord? (cont. 2).

## How can I send alerts to Discord? (cont. 2)

1. Create a Discord webhook
- Create a new webhook in a server using an account with webhook creation and management permissions. Refer to Discord’s [Intro to Webhooks](https://support.discord.com/hc/en-us/articles/228383668-Intro-to-Webhooks) article for instructions.
- Copy the Webhook URL. This URL represents the address where the alert sends a POST request.

2. Set up an alert on TradingView
- Add the above “Discord demo” script to a chart and open the “Create Alert” dialog box.
- Choose one of the script’s alert conditions as the “Condition” in the dialog. If you select the “New High” or “New Low” alerts, choose the “Once Per Bar Close” option in the “Frequency” field to avoid triggering alerts for new highs or lows on an unconfirmed bar. When using the “Test” alert, choose “Only Once” as the “Frequency” option.
- In the “Notifications” tab of the “Create Alert” dialog, select “Webhook URL” and paste the URL of the Discord webhook.

3. Test the integration
- Check that alerts appear in the alert log on TradingView.
- Use the “Test” alert to check whether the webhook works as expected. After the alert fires, check your Discord to see if it received the message.
- If the alert message does not appear in Discord, check whether the pasted webhook URL is correct.
- If the message does not display correctly in Discord, check the JSON format. The minimum required format is {"content": "Your message here"}.

Consult Discord’s [Webhook Resource](https://discord.com/developers/docs/resources/webhook) to learn about advanced JSON message configurations.

For more information about dynamic values in alert messages, refer to [How can I include values that change in my alerts?](by-subject/pine-script-docs/general/pine-script-docs-faq-alerts.md).

To learn about using JSON format in script alerts, see [How can I create JSON messages in my alerts?](by-subject/pine-script-docs/general/pine-script-docs-faq-alerts.md).

## How can I send alerts to Telegram?

Sending TradingView alerts directly to Telegram is challenging due to protocol differences and formatting requirements. One solution is to use an intermediary service, which receives webhook alerts from TradingView, formats them as required by Telegram, and then forwards them to a Telegram bot.
1. Choose a platform like Zapier, Integromat, or Pipedream. Alternatively, programmers can consider developing a custom server script using Node.js or Python.
1. In TradingView, set up alerts to send [webhook requests](https://www.tradingview.com/support/solutions/43000529348-about-webhooks/) to the intermediary service’s provided URL.
1. Configure the intermediary service to reformat TradingView’s incoming requests for Telegram’s API and send the formatted message to a Telegram bot using the sendMessage method.

See the Telegram Bot API [documentation](https://core.telegram.org/bots) for detailed technical information.

[

Previous

#### General](/pine-script-docs/faq/general)[

Next

#### Data structures](/pine-script-docs/faq/data-structures)
