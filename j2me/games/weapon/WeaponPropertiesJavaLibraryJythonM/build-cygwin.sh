#!/usr/bin/env bash
# Jython check of the converted project, run by the exec plugin of its pom (copied into every Jython module by
# python_to_jython_poms.sh). JythonBuildCheck (Java, runs Jython from jython.jar) puts the runtime, the dependency
# projects and this project in one tree under ab/, compiles every project file and imports every project module, then
# copies the sources to META-INF/jython. Tier 3: then runs every pending static initializer (count line). JVM heap capped (-Xmx2g).
# Usage (from the pom): build-cygwin.sh sourceDir outputDir importCheck failOnError [dependencySourceDir...]
JYTHON_HOME="${JYTHON_HOME:-C:/jython2.7.4}"
CHECK="${JYTHON_CHECK:-G:/mnt/bc/mydev/work/allbinary_src/JavaAsXmlToLanguageLibraryM/planned_language_build/jython/JythonBuildCheck.java}"
[ -f "$JYTHON_HOME/jython.jar" ] || { echo "Jython not found: $JYTHON_HOME/jython.jar (set JYTHON_HOME)"; exit 1; }
# A compiled checker (JYTHON_CHECK_CLASSES) is used when given, else the single source file is run
if [ -n "${JYTHON_CHECK_CLASSES:-}" ]; then
    exec java -Xmx2g -Xss16m -Dpython.home="$JYTHON_HOME" -Dpython.cachedir.skip=true -Dpython.console.encoding=UTF-8 \
        -cp "$JYTHON_HOME/jython.jar;$JYTHON_CHECK_CLASSES" JythonBuildCheck "$@"
fi
exec java -Xmx2g -Xss16m -Dpython.home="$JYTHON_HOME" -Dpython.cachedir.skip=true -Dpython.console.encoding=UTF-8 \
    -cp "$JYTHON_HOME/jython.jar" "$CHECK" "$@"
