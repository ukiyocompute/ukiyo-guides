# Train a model on an RTX 5090 with OpenCode

1. Open [Ukiyo on skills.sh](https://skills.sh/ukiyocompute/ukiyo-skill/ukiyo-compute) and check the source is ukiyocompute/ukiyo-skill. Install in the project where you will start OpenCode. Follow [Get started](README.md#get-started). Review the source and any security warnings. Stop if a critical finding remains unresolved.
2. Open a fresh OpenCode session with the [training example](train.py) saved in your project. Ask “Load ukiyo-compute. Show me a live quote for one RTX 5090. Don’t create an account or spend money.” If the Skill is missing, restart the app or gateway and check the project or profile.
3. For account billing, use Node.js 24 or newer and the [Ukiyo CLI](https://github.com/ukiyocompute/ukiyo-cli). Install it on your trusted machine with `npm install -g @ukiyocompute/cli@0.3.2` if needed. Use your existing local profile or review the current terms and privacy notice before consenting to signup. Complete any top-up privately through the official checkout. Confirm available funds and spending limits. Keep credentials out of chat.
4. Review the quote, transfer costs, spending limit and script. A listed rate does not guarantee a host. Replace both placeholders in this paid request only when ready.

   > Rent one RTX 5090 at up to $[rate] per hour and $[total] total. No extra funding or replacement orders. Run train.py once with Python on that GPU using the Ukiyo CLI. Return the JSON results. If provisioning or training fails, tell me immediately and show the rental state.

5. Check for an RTX 5090, CUDA, positive step count and final mean squared error below 10% of its starting value. The script trains on synthetic data for about 45 seconds. It saves no model. If the request times out, recover the same rental by ID. Never submit a second order.
6. Billing can continue after training. Save any outputs promptly. Confirm the exact deployment, including after an error. If still running, say “I authorize termination of deployment [ID]. Terminate it now and confirm final billing.” Termination destroys its data. If the agent disconnects, use the CLI on the same profile to check status and stop the confirmed deployment.
7. Confirm the rental ended, the charge is final, the hold was released and the balance reconciles. If pending, poll the same rental. Never pay twice.

[Documentation](https://docs.u-kiyo.ai)
