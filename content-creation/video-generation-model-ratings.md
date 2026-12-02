# Video Generation Model Ratings

## Summary

The table ranks the video-generation models discussed for general-purpose output. Scores are **provisional, subjective estimates**, not results from a controlled head-to-head test. Actual results can vary substantially with prompt, input image, duration, resolution, and model settings. The rating is for output quality—not price or API convenience.

| Rank | Model | Platform / provider | Rating / 10 | Example price³ | Best fit | Pi/API fit |
|---:|---|---|---:|---|---|---|
| 1 | **Kling 4.0** | Kling; available through services including Runway Dev and Higgsfield | **6.4** | Runway Dev API: **$0.157/sec at 720p**, $0.235/sec at 1080p. Higgsfield lists rates from **$0.126/sec**. | General-purpose video generation; compare resolution modes for the intended use. | **Good.** Available through documented developer APIs; price depends on provider and settings. |
| 2 | **Runway Gen-4.5** | Runway | **6.0** | Runway Dev API: **$0.12/sec**. | General-purpose cinematic text-to-video and image-to-video. | **Good.** Direct Runway Dev API with Python SDK. |
| 3 | **Luma Ray3.2** | Luma | **5.8** | Luma web: **100 credits per 5 sec at 720p** (base); no-keyframe generation may add 30 credits. API billing is separate. | Shot direction and workflows where camera/keyframe control matters. | **Good.** Luma has a developer API; check its API dashboard for the API rate. |
| 4 | **Seedance 2.5** | ByteDance; available through platforms including Pika, Runway Dev, and Higgsfield | **5.1** | Runway Dev API: from **$0.20/sec at 480p**, $0.30/sec at 720p, $0.68/sec at 1080p. Higgsfield API lists from **$0.118/sec**. Pika web: 122 credits per 5-sec 720p clip. | General-purpose text/image-to-video; compare provider and resolution before selecting. | **Good.** Available via developer APIs. It is not Pika 2.5. |
| 5 | **Higgsfield MAGI-2** | Higgsfield | **4.8** | Higgsfield API: from **$0.08/sec at 1080p**. | A model option within Higgsfield’s broader video platform. | **Good.** Official API; this score is for MAGI-2, not all models on Higgsfield. |
| 6 | **Google Flow — Veo 3.1 Lite** | Google Flow | **4.6** | Flow web: **10 credits per 4/6/8-sec generation** for non-Ultra users; 5 credits for Ultra users, at 720p. | Flow’s current Lite option for short video generations. | **Limited for direct API use.** Flow is a web product; its credits are not an API key. Not older Veo 3.1 Quality. |
| 7 | **Pika 2.5** | Pika | **4.5** | Pika web: **20 credits per 5-sec 720p clip**. API pricing is separate and must be quoted from its catalog. | Pika’s own model and creative video workflows. | **Good.** Separate developer API; consumer credits and API balance are distinct. |
| 8 | **Gemini Omni Flash 1.2** | Google Gemini API | **3.8** | Gemini API: about **$0.07/sec at 720p**. Flow web: 3 credits/sec at 720p up to 10 sec. | Native-audio video generation and conversational editing. | **Good.** Available through Google’s developer API; separate from Google Flow. |
| 9 | **Artflow Allium Video** | Artflow | **2.7** | Artflow web: **25 credits/sec at 720p**; no public API price verified. | Specialized actor/identity-focused generation. Its niche identity use may be more relevant than this general-purpose rating suggests. | **Limited.** No supported public third-party generation API was verified. |

³ API rates are illustrative public list rates; the provider, resolution, duration, audio, and references can change the charge. Web-app credits are not directly interchangeable with API billing. Check the provider’s live quote before generating. Sources are linked below.

## How to interpret the ranking

- The scores are close for the top options; don’t treat the precise order as definitive without testing your prompts.
- **Higgsfield, Pika, Google Flow, and Artflow are platforms, not single models.** Ratings above apply to the named model or mode only.
- **Seedance 2.5** may be available from multiple providers. Pricing, request options, output handling, and availability can differ by provider.
- **Google Flow’s Veo 3.1 Lite and Gemini Omni Flash 1.2 are different options.** Flow credits do not automatically grant Gemini API access.
- **Artflow Allium Video** is focused on actors/identity; a specialized model can be a good fit for that task even if its overall score is lower.

## Recommendation for use from Pi

Start by testing **Kling 4.0 and Runway Gen-4.5** through the Runway Dev API, which provides one documented API integration for both. Add **Gemini Omni Flash 1.2** if native audio or conversational editing is important. If cost is the priority, compare a lower-cost option such as Higgsfield Wan 3.0—but validate its output on your own prompts first.

The Pi session previously checked had **no relevant video API keys configured** and no built-in video-generation tool connected. A developer API key and a small local script/tool are required before paid generation can run from Pi. Review the live model/API price before each generation.

## Official references

- [Runway pricing](https://runway.com/pricing) · [Runway Dev API models](https://docs.dev.runwayml.com/guides/models/) · [Runway Dev API pricing](https://docs.dev.runwayml.com/guides/pricing/)
- [Pika pricing](https://pika.art/pricing) · [Pika developer API](https://dev.pika.art/pricing)
- [Luma pricing](https://lumalabs.ai/pricing) · [Luma API](https://lumalabs.ai/api)
- [Higgsfield pricing](https://higgsfield.ai/pricing.md) · [Higgsfield API pricing](https://open.higgsfield.ai/pricing)
- [Google Flow model help](https://support.google.com/flow/answer/16352836) · [Google Gemini video API](https://ai.google.dev/gemini-api/docs/omni)
- [Artflow pricing](https://artflow.ai/pricing)
