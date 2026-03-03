# Permissions

Permissions are organized into five main categories: Workspace, Sharing, Chat, Features, and Settings.

## 1. Workspace Permissions

Controls access to the "Workspace" section where users create and manage resources. Some permissions are dependent on others (e.g., you cannot import models if you cannot access the Models workspace).

| Permission | Description |
Models Access	(Parent) Access the Models workspace to create or edit custom models.
Models Import	(Requires Models Access) Ability to import models from JSON/files.
Models Export	(Requires Models Access) Ability to export models to files.
Knowledge Access	Access the Knowledge workspace to manage knowledge bases.
Prompts Access	(Parent) Access the Prompts workspace to manage custom system prompts.
Prompts Import	(Requires Prompts Access) Ability to import prompts.
Prompts Export	(Requires Prompts Access) Ability to export prompts.
Tools Access	(Parent) Access the Tools workspace to manage functions/tools.
Tools Import	(Requires Tools Access) Ability to import tools.
Tools Export	(Requires Tools Access) Ability to export tools.
Skills Access	Access the Skills workspace to create and manage reusable instruction sets.

## 2. Sharing Permissions

Controls what users can share with the community or make public.

| Permission | Description |
Share Models	(Parent) Ability to share models (make them accessible to others).
Public Models	(Requires Share Models) Ability to make models publicly discoverable.
Share Knowledge	(Parent) Ability to share knowledge bases.
Public Knowledge	(Requires Share Knowledge) Ability to make knowledge bases public.
Share Prompts	(Parent) Ability to share prompts.
Public Prompts	(Requires Share Prompts) Ability to make prompts public.
Share Tools	(Parent) Ability to share tools.
Public Tools	(Requires Share Tools) Ability to make tools public.
Share Skills	(Parent) Ability to share skills.
Public Skills	(Requires Share Skills) Ability to make skills public.
Share Notes	(Parent) Ability to share Notes.
Public Notes	(Requires Share Notes) Ability to make Notes public.

## 3. Chat Permissions

Controls the features available to the user inside the chat interface.

| Permission | Description |
Chat Controls	(Parent) Access to advanced chat settings. Required for Valves, System Prompt, and Parameters.
Model Valves	(Requires Chat Controls) Access to model-specific configuration "valves".
System Prompt	(Requires Chat Controls) Ability to edit the system prompt for a conversation.
Parameters	(Requires Chat Controls) Ability to adjust LLM parameters (e.g., temperature, top_k).
File Upload	Ability to upload files to the chat.
Delete Chat	Ability to delete entire chat conversations.
Delete Message	Ability to delete individual messages.
Edit Message	Ability to edit messages.
Continue Response	Ability to use the "Continue" feature for truncated responses.
Regenerate Response	Ability to regenerate an AI response.
Rate Response	Ability to thumbs up/down responses.
Share Chat	Ability to generate a share link for a chat.
Export Chat	Ability to export chat history.
Speech-to-Text (STT)	Ability to use voice input.
Text-to-Speech (TTS)	Ability to use voice output.
Audio Call	Ability to use the real-time audio call feature.
Multiple Models	Ability to select multiple models for a simultaneous response.
Temporary Chat	(Parent) Ability to toggle "Temporary Chat" (incognito mode/history off). Note: Backend document parsing is disabled in this mode for privacy.
Enforced Temporary	(Requires Temporary Chat) Restricts the user to always use temporary chat (history disabled).

## 4. Features Permissions

Controls access to broad platform capabilities.

| Permission | Description |
API Keys	Ability to generate Personal Access Tokens (API Keys) in User Settings.
Notes	Access to the "Notes" feature.
Channels	Access to the "Channels" feature.
Folders	Ability to use folders for organizing chats.
Web Search	Ability to use Web Search integration.
Image Generation	Ability to use Image Generation tools.
Code Interpreter	Ability to use the Python Code Interpreter.
Direct Tool Servers	Ability to connect to custom Tool Servers in settings.
Memories	Access to the Memories feature for persistent user context.

## 5. Settings Permissions

Controls access to user settings areas.

| Permission | Description |
Interface Settings Access	Ability to access and modify interface settings in user settings.