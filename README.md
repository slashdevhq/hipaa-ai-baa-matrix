<a href="https://slashdev.io/hipaa-compliant-ai"><img src="assets/banner.jpg" alt="Which AI vendors sign a HIPAA BAA? What each one covers, what it leaves out, and a link to the vendor's own page. By Slashdev" width="100%"></a>

# HIPAA BAA list: which AI vendors will sign one?

**If an AI tool will handle patient data for you, you generally need a signed Business Associate Agreement (BAA) with the company behind it first.** This list shows which AI models, voice agents, hosting companies and developer tools will sign one, on which plan, and what the agreement leaves out.

We cover 71 products and plans. Nearly every row links to the vendor's own page, and we say so when it doesn't.

**Last checked: December 19, 2026.** Vendors change these terms often, so open the source before you rely on a row.

**On this page:** [Quick answers](#quick-answers) · [Four checks](#four-checks-before-you-share-patient-data) · [AI assistants](#ai-assistants) · [AI models and APIs](#ai-models-and-apis) · [Voice AI](#voice-ai-and-phone) · [Meetings, support and automation](#meetings-support-and-automation) · [Hosting and databases](#hosting-and-databases) · [Coding tools](#coding-and-monitoring-tools) · [AI receptionist example](#example-an-ai-receptionist-for-a-clinic) · [HIPAA rules](#what-the-hipaa-rules-say) · [2027 changes](#whats-changing-in-2027) · [Questions](#common-questions)

---

## Quick answers

| Question | Short answer |
|---|---|
| **Can I use ChatGPT with patient data?** | Not on Free, Plus, Pro or Business. OpenAI offers a BAA for ChatGPT for Healthcare, ChatGPT for Clinicians, and Enterprise or Edu with the Regulated Workspace |
| **Can I use Claude with patient data?** | Not on Free, Pro, Max, Ultra or Team. Anthropic offers a BAA for Claude Enterprise and the Claude API, for listed features only |
| **Can I use Gemini with patient data?** | With a work account, yes, once your Workspace admin accepts Google's BAA. We found no BAA for personal accounts |
| **Is NotebookLM covered?** | Not the Workspace version, now called Gemini Notebook. The Google Cloud version is on Google's covered list |
| **Is Microsoft Copilot covered?** | Microsoft 365 Copilot on a work account is, but not its web searches. We found no BAA for personal accounts |
| **Is Azure OpenAI covered?** | Yes. Microsoft lists models sold by Azure, which include all Azure OpenAI models. Models from other providers are left out unless Microsoft says otherwise |
| **Is Amazon Bedrock covered?** | Yes, once you accept the AWS BAA |
| **Will Zapier sign a BAA?** | No. Zapier says it can't, and that patient data isn't supported |
| **Can I paste patient data into GitHub Copilot?** | No. GitHub doesn't sign BAAs, and says Microsoft's BAA doesn't apply to it |

A signed BAA doesn't make you HIPAA-compliant by itself. You still need the right settings, access rules and staff habits.

---

## Four checks before you share patient data

<img src="assets/before-you-share-phi.jpg" alt="Four checks for any AI tool. Will they sign a BAA? Is your plan covered? Is the feature covered? Is it set up right? If any answer is no or unclear, keep patient data out until it is settled" width="100%">

1. **Will they sign?** "HIPAA-ready" on a website is not a contract. You need the agreement in place, and a copy on file.
2. **Is your plan covered?** Many vendors only sign on their higher plans. The free version of the same product is often off limits.
3. **Is the feature covered?** This is the one people miss. Web search, plugins, connectors and preview features are often outside a BAA that covers the main product.
4. **Is it set up right?** Some BAAs only apply with certain settings on, such as zero data retention or audit logs.

---

# The list

| Mark | What it means |
|---|---|
| 🟢&nbsp;Yes | The vendor offers a BAA, with no higher plan stated as a requirement. Often only some of its services are covered |
| 🟡&nbsp;Some&nbsp;plans | Only on certain plans, with a paid add-on, or with specific settings |
| 🔴&nbsp;No | The vendor says this plan or product has no BAA |
| ⚪&nbsp;Unclear | We found no clear official answer. Keep patient data out until you have one in writing |

**PHI** means protected health information: patient data that HIPAA protects.

## AI assistants

The apps your staff open in a browser or on a phone.

<!-- table:assistants -->
| Tool and plan | BAA? | How you get it | Watch out for | Source |
|---|---|---|---|---|
| **ChatGPT Free, Plus and Pro** | 🔴&nbsp;No | Not available | OpenAI says these plans may not be used with PHI | [Source](https://cdn.openai.com/osa/baa-hipaa-guide.pdf) |
| **ChatGPT Business** | 🔴&nbsp;No | Not available | Paying per seat does not change this | [Source](https://help.openai.com/en/articles/8660679-how-can-i-get-a-business-associate-agreement-baa-with-openai) |
| **ChatGPT Enterprise and Edu** | 🟡&nbsp;Some&nbsp;plans | Through sales, with the Regulated Workspace | Only listed features. Improved memory is not covered, and connected apps need their own review. OpenAI's pages disagree on Codex Cloud, so ask | [Source](https://help.openai.com/en/articles/8660679-how-can-i-get-a-business-associate-agreement-baa-with-openai) |
| **ChatGPT for Healthcare** | 🟢&nbsp;Yes | Through sales or AWS Marketplace | Only the features on OpenAI's eligible list | [Source](https://help.openai.com/en/articles/20001046-chatgpt-for-healthcare) |
| **ChatGPT for Clinicians** | 🟡&nbsp;Some&nbsp;plans | Online, in Settings > Agreements | One verified US clinician, not a whole practice. The person signing must be authorized to sign | [Source](https://help.openai.com/en/articles/20001202-chatgpt-for-clinicians) |
| **Claude Free, Pro, Max, Ultra and Team** | 🔴&nbsp;No | Not available | Needs an Enterprise plan | [Source](https://support.claude.com/en/articles/13296973-hipaa-ready-enterprise-plans) |
| **Claude Enterprise** | 🟡&nbsp;Some&nbsp;plans | Online. The Primary Owner accepts the BAA and turns on HIPAA | Connectors, MCP servers, plugins, Claude in Chrome and Claude for Microsoft 365 are not covered | [Source](https://support.claude.com/en/articles/13296973-hipaa-ready-enterprise-plans) |
| **Gemini app and Gemini in Workspace** | 🟡&nbsp;Some&nbsp;plans | Online. A Workspace admin accepts Google's BAA | Gemini in Chrome, third-party add-ons and pre-release features are not covered | [Source](https://docs.cloud.google.com/docs/security/compliance/hipaa) |
| **Gemini app switched on as an "Additional Product"** | 🔴&nbsp;No | Use it as a Workspace Core Service instead | Same app, different terms. Check which one your admin turned on | [Source](https://services.google.com/fh/files/misc/gsuite_cloud_identity_hipaa_implementation_guide.pdf) |
| **Gemini app on a personal Google account** | ⚪&nbsp;Unclear | No BAA route published | Every BAA route we found needs Workspace, Cloud Identity or Google Cloud. Keep PHI out | [Source](https://services.google.com/fh/files/misc/gsuite_cloud_identity_hipaa_implementation_guide.pdf) |
| **Gemini Notebook in Workspace (formerly NotebookLM)** | 🔴&nbsp;No | Not available | Google's admin page says it is not covered | [Source](https://knowledge.workspace.google.com/admin/generative-ai/generative-ai-in-google-workspace-privacy-hub) |
| **Gemini Notebook for business (Google Cloud)** | 🟡&nbsp;Some&nbsp;plans | Online. Accept the Google Cloud BAA | A different product from the Workspace version above | [Source](https://docs.cloud.google.com/docs/security/compliance/hipaa) |
| **Microsoft 365 Copilot and Copilot Chat (work accounts)** | 🟡&nbsp;Some&nbsp;plans | Included in Microsoft's data protection terms | Web search queries are not covered, so control or turn off web search | [Source](https://learn.microsoft.com/en-us/copilot/plan/enterprise-data-protection) |
| **Copilot on a personal account, and Copilot Health** | ⚪&nbsp;Unclear | No BAA route published | Consumer product. Keep PHI out | [Source](https://support.microsoft.com/en-us/microsoft-copilot/copilot-health) |
| **Perplexity Enterprise and API** | ⚪&nbsp;Unclear | Ask sales | The terms ban PHI unless a BAA is signed. We found no page that says who can get one | [Source](https://www.perplexity.ai/hub/legal/enterprise-terms-of-service) |
| **Perplexity Free, Pro and Max** | ⚪&nbsp;Unclear | No BAA route published | Consumer product. Keep PHI out | [Source](https://www.perplexity.ai/help-center/en/articles/14035438-what-is-perplexity-health) |
| **Grok apps** | ⚪&nbsp;Unclear | No BAA route found | We could not open xAI's legal pages. Keep PHI out | [Source](https://x.ai/legal/terms-of-service-enterprise) |
<!-- /table:assistants -->

## AI models and APIs

What developers use to build AI into your own software.

<!-- table:model-platforms -->
| Tool and plan | BAA? | How you get it | Watch out for | Source |
|---|---|---|---|---|
| **OpenAI API** | 🟡&nbsp;Some&nbsp;plans | Online, in organization settings. Needs some API usage history first | Only listed endpoints, and only with Modified Retention on for each project | [Source](https://help.openai.com/en/articles/8660679-how-can-i-get-a-business-associate-agreement-baa-with-openai) |
| **Claude API** | 🟡&nbsp;Some&nbsp;plans | Online in the Claude Console if eligible, otherwise through sales | Batch, Files API, code execution, web fetch, the MCP connector and Managed Agents are not covered | [Source](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention) |
| **Claude through AWS, Google Cloud or Microsoft** | 🟡&nbsp;Some&nbsp;plans | Depends on who runs it | Anthropic's BAA does not cover Claude on Amazon Bedrock or Google-managed Claude. There you need the cloud provider's BAA | [Source](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention) |
| **Amazon Bedrock and Bedrock AgentCore** | 🟢&nbsp;Yes | Online. Accept the BAA in AWS Artifact | Only use HIPAA-eligible AWS services around it | [Source](https://aws.amazon.com/compliance/hipaa-eligible-services-reference/) |
| **Generative AI on Google Cloud (formerly Vertex AI)** | 🟡&nbsp;Some&nbsp;plans | Online. Accept the Google Cloud BAA | No pre-release features with PHI. The page does not say whether other companies' models are covered | [Source](https://docs.cloud.google.com/docs/security/compliance/hipaa) |
| **Gemini API and Google AI Studio** | ⚪&nbsp;Unclear | No BAA route found | Not the same as Google Cloud. The terms rule out use in clinical practice | [Source](https://aistudio.google.com/docs/terms) |
| **Azure OpenAI and other models sold by Azure** | 🟢&nbsp;Yes | Included in Microsoft's terms, nothing separate to sign | Web search grounding can send data outside Azure's compliance boundary | [Source](https://servicetrust.microsoft.com/DocumentPage/7adf2d9e-d7b5-4e71-bad8-713e6a183cf3) |
| **Microsoft Foundry models from partners and community** | ⚪&nbsp;Unclear | Ask Microsoft and the model provider | Microsoft's list leaves out third-party model providers unless it says otherwise | [Source](https://servicetrust.microsoft.com/DocumentPage/7adf2d9e-d7b5-4e71-bad8-713e6a183cf3) |
| **Mistral AI** | 🟡&nbsp;Some&nbsp;plans | Request access in its Trust Center | Covers "qualifying services", which it does not define in public | [Source](https://trust.mistral.ai/resources) |
| **Cohere hosted API and apps** | 🔴&nbsp;No | Not available | The terms ban PHI. Cohere may sign a BAA for custom model projects | [Source](https://trustcenter.cohere.com/) |
| **Grok API** | 🟡&nbsp;Some&nbsp;plans | By request, with a questionnaire | The page we could open covers voice. Confirm everything else in writing | [Source](https://docs.grok.com/docs/guides/voice) |
| **Together AI** | 🟢&nbsp;Yes | Through sales | Ask which models and endpoints are covered | [Source](https://www.together.ai/serverless-inference) |
| **GroqCloud** | 🟢&nbsp;Yes | Published BAA addendum that you accept or sign | Beta, preview and free services are not covered | [Source](https://console.groq.com/docs/legal/customer-business-associate-addendum) |
| **Fireworks AI** | 🟢&nbsp;Yes | Through sales | Plan and scope are not published | [Source](https://docs.fireworks.ai/getting-started/glossary) |
| **Hugging Face Inference Endpoints** | ⚪&nbsp;Unclear | Ask sales about Enterprise | The only mention we found is a community article, not an official policy | [Forum post](https://huggingface.co/blog/jeffboudier/soc2-iso27001-ai-compliance-guide) |
| **OpenRouter** | 🔴&nbsp;No | Not available | New data terms start January 10, 2027, so check again | [Source](https://openrouter.ai/blog/insights/governing-team-ai-spend/) |
<!-- /table:model-platforms -->

**The same model can be covered in one place and not in another.** Claude on Amazon Bedrock falls under the AWS agreement, not Anthropic's. Claude from Anthropic falls under Anthropic's. Check the agreement with the company that runs the model for you.

## Voice AI and phone

<!-- table:voice -->
| Tool and plan | BAA? | How you get it | Watch out for | Source |
|---|---|---|---|---|
| **Twilio voice, SIP and SMS** | 🟡&nbsp;Some&nbsp;plans | Through sales. Needs Security Edition or Enterprise Edition | Only products on Twilio's HIPAA Eligible Services list | [Source](https://www.twilio.com/en-us/hipaa) |
| **Twilio AI features, such as Conversation Relay** | 🟡&nbsp;Some&nbsp;plans | Same as above | Most have extra setup rules in Twilio's HIPAA guide | [Source](https://www.twilio.com/en-us/hipaa) |
| **Telnyx voice, SIP, fax and US messaging** | 🟡&nbsp;Some&nbsp;plans | Through sales. You must meet spending levels it does not publish | WebRTC, video, WhatsApp and non-US messaging are not covered | [Source](https://support.telnyx.com/en/articles/3347891-hipaa-baas-and-the-conduit-exception) |
| **Telnyx AI assistants** | 🟡&nbsp;Some&nbsp;plans | Same as above | Only engines Telnyx hosts itself. No PHI in prompts | [Source](https://telnyx.com/resources/architecting-hipaa-telnyx) |
| **Vapi** | 🟡&nbsp;Some&nbsp;plans | Online add-on, $2,000 a month on any plan | Only approved providers. No PHI in prompts or settings | [Source](https://docs.vapi.ai/security-and-privacy/hipaa) |
| **Retell AI** | 🟢&nbsp;Yes | Online, no extra fee | You still need to check the tools you connect to it | [Source](https://docs.retellai.com/general/compliance) |
| **Bland AI** | 🟡&nbsp;Some&nbsp;plans | Enterprise plan | Scope is not published | [Source](https://www.bland.ai/ai-information) |
| **ElevenLabs agents, text to speech and speech to text** | 🟡&nbsp;Some&nbsp;plans | Enterprise plan, through sales | Zero Retention Mode must be on, with approved AI models only | [Source](https://elevenlabs.io/docs/eleven-agents/legal/hipaa) |
| **Deepgram** | 🟡&nbsp;Some&nbsp;plans | Enterprise plan | Ask which features are covered | [Source](https://deepgram.com/pricing) |
| **AssemblyAI speech to text** | 🟢&nbsp;Yes | Its pages differ: online or through sales | Do not assume other products, such as LLM Gateway, are covered | [Source](https://support.assemblyai.com/articles/6377172244-can-you-sign-a-baa) |
| **LiveKit Cloud** | 🟡&nbsp;Some&nbsp;plans | Scale plan (from $500 a month) or Enterprise | For hosted AI models, only those on its list are covered | [Source](https://livekit.com/legal/hipaa) |
| **Cartesia** | 🟡&nbsp;Some&nbsp;plans | Enterprise plan | Ask which features are covered | [Source](https://www.cartesia.ai/learn/cartesia-managed-agents) |
<!-- /table:voice -->

## Meetings, support and automation

<!-- table:meetings-support-automation -->
| Tool and plan | BAA? | How you get it | Watch out for | Source |
|---|---|---|---|---|
| **Zoom and its AI features** | 🟡&nbsp;Some&nbsp;plans | Pro plan at checkout. Business and above through sales | Some AI features may be turned off, and Zoom does not list which | [Source](https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0067751) |
| **Otter.ai** | 🟡&nbsp;Some&nbsp;plans | Enterprise plan with the HIPAA add-on | Signing steps are not public | [Source](https://otter.ai/pricing) |
| **Fireflies** | 🟡&nbsp;Some&nbsp;plans | Enterprise plan with Private Storage | Both the storage setting and the signed BAA are needed | [Source](https://guide.fireflies.ai/articles/3704059205-set-up-hipaa-compliance-for-your-workspace) |
| **Intercom and its Fin AI agent** | 🟡&nbsp;Some&nbsp;plans | Expert plan | Covers all Intercom products, but not the other tools you connect | [Source](https://www.intercom.com/help/en/articles/8827723-contacts-faqs) |
| **Zapier** | 🔴&nbsp;No | Not available | Zapier says PHI is not supported | [Source](https://zapier.com/legal/data-privacy) |
| **Make** | ⚪&nbsp;Unclear | Ask in writing | We found only forum posts, and no offer of a BAA | [Forum post](https://community.make.com/t/sign-baa-for-hipaa-compliance/62960) |
| **n8n Cloud** | ⚪&nbsp;Unclear | Ask in writing | A January 2026 forum reply says there is no BAA. Running n8n on your own covered hosting is a different setup | [Forum post](https://community.n8n.io/t/baa-agreement-for-n8n-cloud/219805) |
<!-- /table:meetings-support-automation -->

## Hosting and databases

<!-- table:hosting-data -->
| Tool and plan | BAA? | How you get it | Watch out for | Source |
|---|---|---|---|---|
| **Amazon Web Services** | 🟢&nbsp;Yes | Online. Accept the BAA in AWS Artifact | PHI only in services on the HIPAA-eligible list | [Source](https://aws.amazon.com/compliance/hipaa-compliance/) |
| **Google Cloud** | 🟢&nbsp;Yes | Online. Accept the BAA | Covered products only, no pre-release features | [Source](https://docs.cloud.google.com/docs/security/compliance/hipaa) |
| **Microsoft Azure** | 🟢&nbsp;Yes | Included in Microsoft's terms | Only services ticked "HIPAA BAA" in Microsoft's scope list | [Source](https://learn.microsoft.com/en-us/azure/compliance/offerings/offering-hipaa-us) |
| **Cloudflare** | 🟡&nbsp;Some&nbsp;plans | Enterprise plan | Workers AI, AI Gateway and Vectorize are on its list | [Source](https://www.cloudflare.com/trust-hub/compliance-resources/hipaa/) |
| **Vercel** | 🟡&nbsp;Some&nbsp;plans | Pro with the $350 a month add-on, or Enterprise | AI Gateway coverage is not clear, so ask | [Source](https://vercel.com/docs/security/compliance) |
| **Supabase** | 🟡&nbsp;Some&nbsp;plans | Team plan or higher, plus the HIPAA add-on | Some security settings are required | [Source](https://supabase.com/docs/guides/deployment/shared-responsibility-model) |
| **Render** | 🟡&nbsp;Some&nbsp;plans | Scale or Enterprise plan, plus 20% on usage | Cannot be undone. Keep PHI out of logs and static sites | [Source](https://render.com/docs/hipaa-compliance) |
| **Railway** | 🟡&nbsp;Some&nbsp;plans | Add-on with a minimum monthly spend | The amount is not published | [Source](https://docs.railway.com/enterprise/compliance) |
| **Fly.io** | 🟢&nbsp;Yes | Online, free for every organization | Keep PHI out of logs and support tickets. Tigris storage needs its own BAA | [Source](https://fly.io/legal/security-questionnaire/) |
| **DigitalOcean** | 🟢&nbsp;Yes | Ask for the BAA | Only its Covered Products. Managed databases were not on the list we saw, dated July 2024 | [Source](https://www.digitalocean.com/blog/host-ephi-on-select-digitalocean-products) |
| **Databricks on AWS** | 🟡&nbsp;Some&nbsp;plans | Compliance security profile and an active BAA | Check the list of supported preview features | [Source](https://docs.databricks.com/aws/en/security/privacy/hipaa) |
| **Snowflake** | 🟡&nbsp;Some&nbsp;plans | Business Critical edition or higher | Its edition page does not say whether Cortex AI is covered | [Source](https://docs.snowflake.com/en/user-guide/intro-editions) |
| **MongoDB Atlas** | 🟢&nbsp;Yes | Included for pay-as-you-go accounts | If you pay by invoice under an order form, you must ask for it | [Source](https://www.mongodb.com/products/platform/trust/hipaa) |
| **Pinecone** | 🟡&nbsp;Some&nbsp;plans | Standard plan with the $190 a month add-on (6-month minimum), or Enterprise | You must turn on audit logs | [Source](https://docs.pinecone.io/guides/manage-cost/understanding-cost) |
<!-- /table:hosting-data -->

## Coding and monitoring tools

Patient data ends up here by accident: a real record pasted into a prompt, or a name inside an error message.

<!-- table:coding-monitoring -->
| Tool and plan | BAA? | How you get it | Watch out for | Source |
|---|---|---|---|---|
| **GitHub, including Copilot** | 🔴&nbsp;No | Not available | Microsoft's BAA does not apply to GitHub. We read this as including Copilot | [Source](https://ghec.github.trust.page/faq) |
| **Cursor (docs now say "Grok Build")** | 🟡&nbsp;Some&nbsp;plans | Enterprise plan, through sales | Only eligible services and models | [Source](https://docs.grok.com/build/agents-window/enterprise/baa) |
| **Claude Code** | 🟡&nbsp;Some&nbsp;plans | Claude Enterprise with the separate HIPAA configuration applied | VS Code and JetBrains extensions are not covered. Turning on HIPAA alone is not enough | [Source](https://support.claude.com/en/articles/13296973-hipaa-ready-enterprise-plans) |
| **Sentry** | 🟡&nbsp;Some&nbsp;plans | Business plan or higher | Scrub PHI from error reports anyway | [Source](https://docs.sentry.io/security-legal-pii/security/terms.md) |
| **Datadog** | 🟢&nbsp;Yes | Through your account team | Only services on its eligible lists | [Source](https://www.datadoghq.com/legal/hipaa-eligible-services/) |
<!-- /table:coding-monitoring -->

**The safest setup for coding tools is to keep real patient data away from them.** Develop with made-up records, and strip patient details from logs before they leave your system.

**Want the data?** Everything above is in [`data/vendors.json`](data/vendors.json), including the sentence we relied on for each row.

---

## Example: an AI receptionist for a clinic

<img src="assets/ai-receptionist-chain.jpg" alt="Check the BAA at every step of an AI receptionist call: the phone line, speech to text, the AI model, and your own systems such as the calendar, EHR, logs and error tracking" width="100%">

One phone call can pass through five or six companies. A patient says "I need to move my appointment with Dr. Lee", and that sentence may touch:

| Step | What it does | Check on this list |
|---|---|---|
| **Phone line** | Carries the call and may record it | Twilio, Telnyx |
| **Voice platform** | Runs the conversation | Retell AI, Vapi, Bland AI, LiveKit |
| **Speech to text** | Turns the voice into words | Deepgram, AssemblyAI |
| **AI model** | Works out what the patient wants | OpenAI, Claude, Gemini, Bedrock, Azure |
| **Text to speech** | Speaks the answer | ElevenLabs, Cartesia |
| **Your systems** | Book the visit and keep the logs | Your EHR, hosting, Sentry, Datadog |

Ask the voice platform which of these its own BAA covers, and which you have to sign for separately. Get the answer in writing.

---

## Questions to ask a vendor

Copy these into an email:

```text
1. Will you sign a BAA with us, and on which plan?
2. Which products and features does it cover? Which are left out?
3. Do web search, plugins, connectors and preview features fall under it?
4. Which settings do we have to turn on for it to apply?
5. Do you keep our prompts, files or recordings? For how long?
6. Is our data ever used to train models?
7. Which other companies handle our data, and do you have BAAs with them?
8. How quickly will you tell us about a breach?
9. What happens to our data when we leave?
```

---

## What the HIPAA rules say

- **Who needs a BAA.** A company that creates, receives, maintains or transmits PHI for you is a business associate. So are its own subcontractors that do the same. ([45 CFR 160.103](https://www.ecfr.gov/current/title-45/section-160.103))
- **It has to be in writing.** You may only let a business associate handle PHI once you have its written assurance that it will protect it. ([45 CFR 164.502(e)](https://www.ecfr.gov/current/title-45/section-164.502), [164.308(b)](https://www.ecfr.gov/current/title-45/section-164.308))
- **What it must contain.** HIPAA lists the terms a BAA needs. ([45 CFR 164.504(e)](https://www.ecfr.gov/current/title-45/section-164.504))
- **Not looking at the data is no excuse.** HHS said in 2013 that a company storing PHI is a business associate even if it never views it. The exception for pure carriers, such as the postal service or an internet provider, is narrow. ([78 FR 5566](https://www.federalregister.gov/documents/2013/01/25/2013-01073/modifications-to-the-hipaa-privacy-security-enforcement-and-breach-notification-rules-under-the))
- **De-identified data is different.** Data that meets one of HIPAA's two de-identification methods is no longer PHI. Removing the name is not enough. ([45 CFR 164.514](https://www.ecfr.gov/current/title-45/section-164.514))

## What's changing in 2027

HHS published a [final rule updating the HIPAA Privacy Rule](https://www.federalregister.gov/d/2026-23429) on November 19, 2026. It is mostly about patients' access to their records and about coordinating care, but some BAAs may need updating too.

| Date | What happens |
|---|---|
| **January 19, 2027** | The rule takes effect |
| **July 19, 2027** | You must comply with it |
| **January 18, 2028** | The latest date an older BAA can stay in use without an update |

**The extra time only applies to some agreements.** The BAA must have been in place and compliant before November 19, 2026, and must not be renewed or modified between January 19 and July 19, 2027. If you renew or change it on or after July 19, 2027, the extra time ends that day.

**What to do now:** list your BAAs with their signing and renewal dates, and ask your lawyer which ones need new wording.

A separate [proposal to tighten the Security Rule](https://www.federalregister.gov/d/2024-30983), from January 2025, is not final.

---

## Common questions

**Is there a HIPAA-certified AI?**
No. HHS doesn't certify software as HIPAA-compliant. Look for a signed BAA, the right setup, and proof of security work such as a SOC 2 report.

**Does paying for ChatGPT make it HIPAA-compliant?**
No. Plus, Pro and Business are paid plans, and OpenAI doesn't offer a BAA for any of them.

**Can I use AI without a BAA if I remove the patient's name?**
Usually not. Dates, phone numbers, addresses, record numbers and photos can all identify someone. The data has to meet one of HIPAA's two de-identification methods.

**If the data is encrypted, do I still need a BAA?**
Plan on it. A company that stores PHI for you is a business associate even if it doesn't look at the data.

**Does our hosting company's BAA cover the AI tools we run on it?**
Only the services that company names. An outside AI API you call from that server needs its own BAA.

**Do open-source models need a BAA?**
A model you run yourself has no vendor behind it, so there's nobody to sign with. The company hosting the server it runs on still needs a BAA.

**What if a vendor isn't on this list?**
That tells you nothing about the vendor. Send them the [questions above](#questions-to-ask-a-vendor), and [suggest it](CONTRIBUTING.md) so we can add it.

---

## How we check

- We read what each vendor publishes: help pages, legal terms and trust centers. We don't see private contracts, so your agreement may say more or less than this list.
- Each row keeps the sentence we relied on, where we found one, and the date we checked it.
- A script opens the pages again and flags any where that sentence has gone. PDFs and pages that need a browser are opened by hand.
- When official pages disagree, or we can't find a clear answer, we mark the row or say so next to it.
- No vendor pays to be listed, and the order isn't a ranking.

**Found a mistake, or work at one of these companies?** [Tell us](CONTRIBUTING.md) and include a link to the official page.

**This is general information, not legal advice.** Have your lawyer or compliance lead review any agreement before you share patient data.

---

## Who makes this

**[Slashdev](https://slashdev.io) is an AI-first software development company.** We build HIPAA-compliant software for medical practices, dental groups and healthcare companies, and we check these agreements as part of that work. Slashdev signs a BAA before any patient data is shared.

| If you need | Start here |
|---|---|
| Private AI that can work with patient data | [HIPAA-compliant AI](https://slashdev.io/hipaa-compliant-ai) |
| Reports and tools on top of your EHR | [EHR integrations](https://slashdev.io/ehr-integrations) |
| A patient or clinician app | [Healthcare app development](https://slashdev.io/healthcare-app-development) |
| An AI agent for calls, intake or scheduling | [AI agent development](https://slashdev.io/ai-agent-development) |
| A security check on an app built with AI tools | [AI code security audit](https://slashdev.io/ai-code-security-audit) |

See how it works for a real practice in the [Blue Sky MD case study](https://slashdev.io/our-portfolio/blue-sky-md), read our free report, [AI in Healthcare 2026](https://slashdev.io/ai-in-healthcare-2026), or **[book a call](https://slashdev.io/book)**.

---

## License

The guide and data are under [CC BY 4.0](LICENSE): use them anywhere, with credit and a link to Slashdev. The scripts are under the [MIT License](LICENSE-CODE).

Product names and trademarks belong to their owners. Being listed here doesn't mean a company endorses Slashdev or works with us.
