[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [api-server/ai/litellm](../index.md) / HELPER\_CONFLICTING\_ENV

# Variable: HELPER\_CONFLICTING\_ENV

> `const` **HELPER\_CONFLICTING\_ENV**: readonly \[`"ANTHROPIC_AUTH_TOKEN"`, `"ANTHROPIC_API_KEY"`\]

Defined in: [ui/src/api-server/ai/litellm.ts:80](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/api-server/ai/litellm.ts#L80)

Claude Code credentials that outrank an `apiKeyHelper`. Set alongside
cc-sso-helper they make it hand LiteLLM an SSO JWT instead of the `sk-`
virtual key ("LiteLLM Virtual Key expected"), so the helper never sees them.
