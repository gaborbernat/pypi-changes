Skip yanked releases when picking a package's latest version, so no output suggests upgrading to a withdrawn release,
and no longer crash on a project with no stable release and a version outside PEP 440, such as `2004d`.
