Release Notes
=============

v0.6.1 (12/28/2026)
-------------------
- `0ed76ef <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/0ed76efb21f964055251441644775fd64e493e9a>`_ chore: Release ``v0.6.1``
- `c95d10d <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/c95d10dd90b2ceaed258e8ff7d0ca031a8695c19>`_ chore: Update TODO and suppress PyCharm warnings
- `7c78fb0 <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/7c78fb0feeac0db42a4ee31fc5f985730e0ef1b8>`_ refactor: Make ``session_valid_until`` human-readable format
- `457321d <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/457321d5f4feca2ea51c2250f3a1866d342b1726>`_ feat: Store expiration timestamp as a cookie along with session_token
- `9a0fea9 <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/9a0fea982325a067c5f6e14887ddd2d982e70e0b>`_ perf: Replace python's ``time`` module with ``sqlite``'s ``unixepoch``
- `fbf4f8b <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/fbf4f8b8ecc15170a0c25acfde1166457a7d0174>`_ docs: Update docstrings and fix logger using f-strings
- `a932d38 <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/a932d38decb997e9d8802a0319bedc4f9b7a5d9b>`_ feat: Clear left over sessions when server is started and include an option to retain failures
- `cd16a4e <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/cd16a4e9cb55a38b0a0b0035519fa395ae2e381e>`_ Update release notes

v0.6.0 (12/26/2026)
-------------------
- `89ecb43 <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/89ecb43c44445bb8ad986a9d372e3ae848ace59b>`_ chore: Release ``v0.6.0``
- `f25c4f8 <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/f25c4f8f690a9146b4aa97c8f13eb6d7e804a5fa>`_ docs: Update README.md
- `a4571fe <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/a4571fee0060a5edbba9ad485f6d459361dfd442>`_ lint: Update linter to cover modules in ``tests`` directory
- `d222709 <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/d222709e091196393d5126c905979011e51eb357>`_ test: Update unit tests
- `682aeb8 <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/682aeb87d56f74ffd8e23f0932d11aefc9896bf1>`_ feat: Allow users to provide db_path and failure_ttl as args
- `1303cb5 <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/1303cb5cfde1c163c32eb3116c9207960c3ae0dd>`_ test: Update unit tests
- `3b55857 <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/3b558579ef748cfa869d9a79e9f71d773d2ff734>`_ refactor: Move all parameters to a new ``BaseModel``
- `01a4728 <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/01a4728238de5c1bfa7bab1064ce797493dc1635>`_ feat: Introduce ``max_sessions`` to restrict the number of active sessions to authenticate
- `ed7af69 <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/ed7af69f29ca9a559d2fe08f16f16638dccc8a23>`_ Update release notes

v0.5.0 (10/13/2026)
-------------------
- `81d4dc5 <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/81d4dc528a675b277f1c0264c9d5b7ee5be316e2>`_ chore: Release ``v0.5.0``
- `26f45f6 <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/26f45f6c1513fd7812efd4ab0cd24b3547969565>`_ perf: Check all kwargs before resolving env vars
- `84b22bd <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/84b22bd9bb334ac80e9b271b6428d6eedec9d262>`_ test: Update unit tests for DB session storage
- `d916614 <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/d91661415e2a79b41c6dec765856337abe014f6b>`_ feat: Support multiple workers and convert project to apply stateless auth checks over in-memory
- `19cff1b <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/19cff1bfe874276bab1408e25849ab2f19e66e1f>`_ Update release notes

v0.4.1 (08/31/2026)
-------------------
- `174df43 <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/174df43ef7cfddb3c0aff0a95b9a15e79a46ebcb>`_ chore: Release ``v0.4.1``
- `71a96e5 <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/71a96e5d5d73d0d11303f34ed9e8f32658c0113b>`_ refactor: Update docstrings and type-hints
- `84fe0f7 <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/84fe0f703d299f6d09db6ddbdb8db4d9a3f9bc97>`_ perf: Log the request path in session validation
- `e696c2d <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/e696c2df294758478774a4eed202abe0d8ebb020>`_ Update release notes

v0.4.0 (06/07/2026)
-------------------
- `2e05b47 <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/2e05b471a20bb96ec962e367ca64b6a5c1d6c770>`_ chore: Release ``v0.4.0``
- `64d4913 <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/64d4913595e64ce3991aad5ddbde52edd009352b>`_ test: Update unit tests to extend code coverage
- `9ac9664 <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/9ac9664bc808cc875883af62f418af55e04b97d2>`_ lint: Run and update linter
- `f21e579 <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/f21e579f247d5af1b5d1e46a0e3792c4814592e4>`_ ci: Update GHA workflows for a fully automated release process
- `9f6935b <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/9f6935bb649aaf966de5c4a2edda59d059b31e3d>`_ feat: Add an option to generate TOTP token via CLi
- `7e7ef38 <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/7e7ef38cbf5265854975a6789801e13f0fb75093>`_ chore: Update ``.gitignore``
- `86307dc <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/86307dc8c7115857bb29d8c81bcc92de63858f79>`_ refactor: Add fallback options as a model parameter instead of individual strings
- `6fd4a7b <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/6fd4a7ba176c5b42ba8625b40db5daf9b1f5fd4a>`_ test: Update existing test cases and add new ones for TOTP
- `9f11049 <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/9f1104903e446cca047695b83d8f990e5fb51763>`_ chore: Set an upper bound value for session timeout
- `5452cb9 <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/5452cb9ea0b4701e1fffce9515c4b94f099aa895>`_ chore: Add a warning message when instantiated without 2FA using TOTP
- `092574d <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/092574d351a9692f634ed6c6a19387972a565fe0>`_ ci: Extend python-publish GHA to include auto-update release notes
- `1584b11 <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/1584b116451c60eabaf85dad34d72c74466551b7>`_ chore: Bump dev and test dependencies
- `ecf11fb <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/ecf11fb316e3a1c1fc8135b2c0bf9d39a5931559>`_ ci: Bump dependency versions in code coverage GHA
- `f2dd92f <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/f2dd92f02be84e79774182f41ab27b820685387b>`_ chore: Update release notes manually
- `0574ed9 <https://github.com/thevickypedia/FastAPI-UI-Auth/commit/0574ed9c7113f197f571f0e541f6c127df97d6ab>`_ feat: Implement an OTP auth mechanism for optional extra layer of protection

v0.3.2 (03/22/2026)
-------------------
- fix: Fix missing ``request`` param for ``TemplateResponse`` required by ``starlette==1.0.0``
- **Full Changelog**: https://github.com/thevickypedia/FastAPI-UI-Auth/compare/v0.3.1...v0.3.2

v0.3.1 (03/06/2026)
-------------------
- **fix**: Avoid ``AttributeError`` when the server restarts and there are no stored tokens in memory
- **refactor**: Hide all routes added by ``FastAPI-UI-Auth`` in the documentation schema
- **feat**: Dynamically mirror route attributes when registering secure routes
- **ci**: Ensure tests pass before publishing and fix intermittent workflow failures
- **ci**: Avoid running unit tests during version bumps
- **Full Changelog**: https://github.com/thevickypedia/FastAPI-UI-Auth/compare/v0.3.0...v0.3.1

v0.3.0 (03/05/2026)
-------------------
- **refactor**: Replace custom ``APIParameters`` with actual ``FastAPI`` route objects
- **perf** Replace ``Timer`` to track session expiry with a server side validation
- **tests** Add unit tests with 100% code coverage
- **ci**: Add Github Actions workflow for testing and code coverage
- **Full Changelog**: https://github.com/thevickypedia/FastAPI-UI-Auth/compare/v0.2.3...v0.3.0

v0.2.3 (03/05/2026)
-------------------
- **fix**: Avoid env vars overriding kwargs
- **refactor**: Remove ``dotenv`` dependency
- **Full Changelog**: https://github.com/thevickypedia/FastAPI-UI-Auth/compare/v0.2.2...v0.2.3

v0.2.2 (02/05/2026)
-------------------
- **fix**: Remove dependency version pinning to avoid conflicts
- **Full Changelog**: https://github.com/thevickypedia/FastAPIAuthenticator/compare/v0.2.1...v0.2.2

v0.2.1 (11/25/2025)
-------------------
- **fix**: Avoid pre-mature validation for username and password fields
- **chore**: Upgrade requirements
- **Full Changelog**: https://github.com/thevickypedia/FastAPIAuthenticator/compare/v0.2.0...v0.2.1

v0.2.0 (07/03/2025)
-------------------
- **feature**: Includes an option to pass custom logger
- **chore**: Redefined project structure to adapt pypi packaging
- **Full Changelog**: https://github.com/thevickypedia/FastAPIAuthenticator/compare/v0.1.1...v0.2.0

v0.1.1 (06/24/2025)
-------------------
- **chore**: Reduces overhead and removes code redundancy
- **Full Changelog**: https://github.com/thevickypedia/FastAPIAuthenticator/compare/v0.1.0...v0.1.1

v0.1.0 (06/23/2025)
-------------------
- **feature**: Includes support for websockets authentication
- **fix**: Fix breakage on multiple sessions
- **chore**: Uses all HTML templates for appropriate responses
- **chore**: Includes a parameter loader to support multiple endpoints
- **Full Changelog**: https://github.com/thevickypedia/FastAPIAuthenticator/compare/v0.0.1...v0.1.0

v0.0.1 (06/22/2025)
-------------------
- Create a base python module to enable ``username``/``password`` authentication for any specific route
- Transmits ``username`` and ``password`` securely by encrypting ``credentials`` → ``hex`` → ``hash + timestamp``
- Includes basic templates for UI authentication
- **Full Changelog**: https://github.com/thevickypedia/FastAPIAuthenticator/compare/v0.0.0-a...v0.0.1

v0.0.0-a (06/21/2025)
---------------------
- Release alpha version
- **Full Changelog**: https://github.com/thevickypedia/FastAPIAuthenticator/commits/v0.0.0-a
