# Architecture & Workflow Diagrams

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    User Interface Layer                      │
│                                                               │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐            │
│  │ CLI (Typer)│  │   Demo     │  │   Check    │            │
│  │  Commands  │  │   Mode     │  │Requirements│            │
│  └─────┬──────┘  └─────┬──────┘  └─────┬──────┘            │
│        └─────────────────┼──────────────┘                    │
└──────────────────────────┼───────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                  LangGraph Workflow Engine                   │
│                                                               │
│  ┌──────────────────────────────────────────────────────┐   │
│  │              StateGraph Orchestration                 │   │
│  │                                                        │   │
│  │   [Entry] ──▶ [Dependency Manager] ──▶ [Compiler]   │   │
│  │                                           │           │   │
│  │                                           ▼           │   │
│  │                                    {Success/Fail?}   │   │
│  │                                      │          │     │   │
│  │                                      ▼          ▼     │   │
│  │                                   [END]    [Fixer]   │   │
│  │                                              │        │   │
│  │                                              │        │   │
│  │                                              └─▶(loop)│   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                    Node Execution Layer                      │
│                                                               │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │  Dependency  │  │   Compiler   │  │    Fixer     │      │
│  │   Manager    │  │              │  │  (Claude AI) │      │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘      │
│         │                  │                  │              │
└─────────┼──────────────────┼──────────────────┼──────────────┘
          │                  │                  │
          ▼                  ▼                  ▼
┌─────────────────────────────────────────────────────────────┐
│                   External Systems Layer                     │
│                                                               │
│  ┌──────────┐    ┌──────────┐    ┌────────────────┐        │
│  │  File    │    │  Maven   │    │  Anthropic     │        │
│  │  System  │    │(subprocess)   │  Claude API    │        │
│  └──────────┘    └──────────┘    └────────────────┘        │
└─────────────────────────────────────────────────────────────┘
```

## 🔄 Detailed Workflow

```
┌─────────────────────────────────────────────────────────────────┐
│                    INITIALIZATION PHASE                          │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │  Create Initial │
                    │  AgentState     │
                    │  - project_root │
                    │  - status: PENDING
                    └────────┬────────┘
                             │
┌────────────────────────────┴────────────────────────────────────┐
│                   NODE 1: DEPENDENCY MANAGER                     │
│                                                                   │
│  1. Read pom.xml                                                 │
│  2. Find Spring Boot parent version pattern                      │
│  3. Replace 2.7.x → 3.2.0                                       │
│  4. Find Java version                                            │
│  5. Replace 11 → 17                                             │
│  6. Update compiler source/target                                │
│  7. Write updated pom.xml                                        │
│                                                                   │
│  Return: {build_status: "COMPILING"}                            │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                      NODE 2: COMPILER                            │
│                                                                   │
│  1. Execute: mvn clean compile                                   │
│  2. Capture stdout + stderr                                      │
│  3. Check exit code                                              │
│     ├─ 0: SUCCESS → return {build_status: "SUCCESS"}           │
│     └─ 1: FAILED → Parse errors                                │
│                                                                   │
│  4. Parse Maven output:                                          │
│     - Find [ERROR] lines                                         │
│     - Extract file path (.java files)                            │
│     - Extract error message                                      │
│     - Extract line numbers                                       │
│                                                                   │
│  Return: {build_status: "FAILED",                               │
│           current_error: "...",                                 │
│           failed_file: "..."}                                   │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
                    ┌────────────────┐
                    │   ROUTER       │
                    │  Should        │
                    │  Continue?     │
                    └────────┬───────┘
                             │
            ┌────────────────┼────────────────┐
            │                │                 │
            ▼                ▼                 ▼
      ┌─────────┐    ┌──────────────┐   ┌─────────┐
      │ SUCCESS │    │ FAILED &      │   │ FAILED &│
      │         │    │ iterations<5  │   │ iter≥5  │
      └────┬────┘    └──────┬───────┘   └────┬────┘
           │                │                  │
           ▼                ▼                  ▼
        [END]        ┌─────────────┐        [END]
                     │   NODE 3:   │
                     │   FIXER     │
                     └──────┬──────┘
                            │
┌───────────────────────────┴──────────────────────────────────────┐
│                         NODE 3: FIXER                             │
│                                                                    │
│  1. Read failed file content                                      │
│  2. Initialize Claude 3.5 Sonnet                                  │
│     - Model: claude-3-5-sonnet-20240620                          │
│     - Temperature: 0.1                                            │
│     - Max tokens: 4096                                            │
│                                                                    │
│  3. Create detailed prompt:                                       │
│     - Migration context (Boot 2.7 → 3.2)                         │
│     - Current error message                                       │
│     - Full file content                                           │
│     - Instructions for fixing                                     │
│     - Common patterns (javax → jakarta)                          │
│                                                                    │
│  4. Send to Claude API                                            │
│  5. Receive fixed code                                            │
│  6. Strip markdown formatting                                     │
│  7. Write fixed code to file                                      │
│  8. Increment iteration counter                                   │
│                                                                    │
│  Return: {build_status: "COMPILING",                             │
│           iterations: N+1}                                        │
└────────────────────────────┬─────────────────────────────────────┘
                             │
                             │ (Loop back to Compiler)
                             ▼
                    ┌────────────────┐
                    │   COMPILER     │
                    │   (retry)      │
                    └────────────────┘
```

## 📊 State Transitions

```
┌─────────────────────────────────────────────────────────────────┐
│                      AGENT STATE MACHINE                         │
└─────────────────────────────────────────────────────────────────┘

  State: PENDING
  iterations: 0
       │
       │ [dependency_manager]
       ▼
  State: COMPILING
  iterations: 0
       │
       │ [compiler]
       ▼
  ┌────────────────┐
  │   DECISION     │
  └────────────────┘
       │
       ├─────────────────┐
       │                 │
       ▼                 ▼
  State: SUCCESS    State: FAILED
  iterations: 0     iterations: 0
       │            current_error: "..."
       │            failed_file: "..."
       │                 │
       │                 │ [fixer]
       │                 ▼
       │            State: COMPILING
       │            iterations: 1
       │                 │
       │                 │ [compiler]
       │                 ▼
       │            ┌────────────────┐
       │            │   DECISION     │
       │            └────────────────┘
       │                 │
       │                 ├─────────────────┐
       │                 ▼                 ▼
       │            State: SUCCESS    State: FAILED
       │            iterations: 1     iterations: 1
       │                 │                 │
       │                 │                 │ [Continue if <5]
       │                 │                 │ [Loop to fixer]
       │                 │                 │
       ▼                 ▼                 ▼
    [END]            [END]        [Increment & Loop]
                                  (up to 5 times)
```

## 🔍 Error Detection & Parsing

```
┌─────────────────────────────────────────────────────────────────┐
│                  MAVEN ERROR PARSING LOGIC                       │
└─────────────────────────────────────────────────────────────────┘

Maven Output:
│
├─ [INFO] lines          → Ignored
│
├─ [WARNING] lines        → Ignored
│
└─ [ERROR] lines          → PARSED!
    │
    ├─ Pattern 1: [ERROR] /path/to/file.java:[line,col] error msg
    │   ├─ Extract: file_path
    │   ├─ Extract: line_number
    │   └─ Extract: error_message
    │
    ├─ Pattern 2: [ERROR] /path/to/file.java: error msg
    │   ├─ Extract: file_path
    │   └─ Extract: error_message
    │
    └─ Pattern 3: [ERROR] package/import errors
        ├─ Search for .java in line
        └─ Extract: file_path & error_message

Result:
┌────────────────────────────┐
│ current_error: "Line 10:  │
│   package javax.servlet    │
│   does not exist"          │
├────────────────────────────┤
│ failed_file:               │
│   "src/main/java/com/      │
│   example/Controller.java" │
└────────────────────────────┘
```

## 🤖 Claude AI Fixing Process

```
┌─────────────────────────────────────────────────────────────────┐
│                    AI FIXING WORKFLOW                            │
└─────────────────────────────────────────────────────────────────┘

Input to Claude:
┌────────────────────────────────────────────────────────────────┐
│ CONTEXT:                                                        │
│ - Migration: Spring Boot 2.7 → 3.2                            │
│ - Java: 11 → 17                                                │
│ - Key change: javax.* → jakarta.*                             │
│                                                                 │
│ ERROR:                                                          │
│ {current_error}                                                │
│                                                                 │
│ FILE PATH:                                                      │
│ {failed_file}                                                  │
│                                                                 │
│ CURRENT CODE:                                                   │
│ ```java                                                         │
│ {file_content}                                                 │
│ ```                                                             │
│                                                                 │
│ INSTRUCTIONS:                                                   │
│ 1. Fix the compilation error                                   │
│ 2. Update javax.* → jakarta.*                                  │
│ 3. Fix deprecated patterns                                     │
│ 4. Maintain functionality                                      │
│ 5. Return ONLY fixed code                                      │
└────────────────────────────────────────────────────────────────┘
                              │
                              ▼
                    ┌──────────────────┐
                    │  Claude 3.5      │
                    │  Sonnet          │
                    │  Processing      │
                    └─────────┬────────┘
                              │
                              ▼
Output from Claude:
┌────────────────────────────────────────────────────────────────┐
│ ```java                                                         │
│ package com.example;                                            │
│                                                                 │
│ import jakarta.persistence.Entity;  // ✓ Fixed                │
│ import jakarta.persistence.Id;      // ✓ Fixed                │
│ import jakarta.servlet.http.HttpServletRequest; // ✓ Fixed    │
│ import jakarta.validation.Valid;    // ✓ Fixed                │
│ ...                                                             │
│ ```                                                             │
└────────────────────────────────────────────────────────────────┘
                              │
                              ▼
                    ┌──────────────────┐
                    │ Post-processing: │
                    │ - Strip markdown │
                    │ - Trim content   │
                    └─────────┬────────┘
                              │
                              ▼
                    ┌──────────────────┐
                    │ Write to file    │
                    └──────────────────┘
```

## 📈 Iteration Strategy

```
Attempt 1: Fix obvious issues (javax → jakarta)
           ├─ Success? → END
           └─ Failed? → Continue

Attempt 2: Fix remaining import issues
           ├─ Success? → END
           └─ Failed? → Continue

Attempt 3: Fix API usage patterns
           ├─ Success? → END
           └─ Failed? → Continue

Attempt 4: Fix configuration issues
           ├─ Success? → END
           └─ Failed? → Continue

Attempt 5: Final comprehensive fix
           ├─ Success? → END
           └─ Failed? → END (Max iterations reached)
```

## 🎨 CLI Command Flow

```
User runs: python run_agent.py demo

        │
        ▼
┌──────────────────┐
│  Typer CLI       │
│  Entry Point     │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ demo() function  │
└────────┬─────────┘
         │
         ├─ Step 1: Check if sample_app exists
         │          └─ If cleanup flag: delete & recreate
         │
         ├─ Step 2: create_dummy_app("sample_app")
         │          ├─ Create directory structure
         │          ├─ Generate pom.xml (Boot 2.7.5)
         │          ├─ Generate Java files (with javax)
         │          └─ Generate application.properties
         │
         ├─ Step 3: run_migration("sample_app", verbose=True)
         │          ├─ Create LangGraph agent
         │          ├─ Initialize state
         │          ├─ Stream execution
         │          └─ Return final state
         │
         └─ Step 4: Display results
                    ├─ Show success/failure
                    ├─ Print statistics
                    └─ Show next steps
```

---

**Diagrams Version**: 1.0  
**Last Updated**: February 8, 2026