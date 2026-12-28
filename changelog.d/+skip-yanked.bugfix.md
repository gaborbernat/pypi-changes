Report the newest release that is not yanked as the latest version, so `--output requirements` no longer suggests a
yanked release, and stop failing on projects whose only other releases have versions that are not valid under PEP 440.
