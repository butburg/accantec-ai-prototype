# Open WebUI Permissions Reference

## Purpose
Reference list of permission groups and what each group controls.

## 1) Workspace Permissions
Controls access to Workspace resources and content lifecycle actions.

- Models Access (parent)
- Models Import / Export (requires Models Access)
- Knowledge Access
- Prompts Access (parent), Prompts Import / Export
- Tools Access (parent), Tools Import / Export
- Skills Access

## 2) Sharing Permissions
Controls whether resources can be shared and/or made public.

- Share/Public Models
- Share/Public Knowledge
- Share/Public Prompts
- Share/Public Tools
- Share/Public Skills
- Share/Public Notes

## 3) Chat Permissions
Controls in-chat editing and runtime capabilities.

- Chat Controls (parent)
- Model Valves, System Prompt, Parameters
- File Upload
- Delete/Edit operations
- Continue/Regenerate/Rate response
- Share/Export chat
- STT, TTS, Audio Call
- Multiple Models
- Temporary Chat / Enforced Temporary

## 4) Features Permissions
Controls access to broader platform functions.

- API Keys
- Notes, Channels, Folders
- Web Search
- Image Generation
- Code Interpreter
- Direct Tool Servers
- Memories

## 5) Settings Permissions
Controls user settings scope.

- Interface Settings Access

## Related
- ./role-profiles-architect-operator.md
