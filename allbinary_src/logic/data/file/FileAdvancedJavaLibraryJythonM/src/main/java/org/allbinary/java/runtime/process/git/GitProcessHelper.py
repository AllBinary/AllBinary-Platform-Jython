# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2026 AllBinary 
#  
# By agreeing to this license you and any business entity you represent are 
# legally bound to the AllBinary Open License Version 1 legal agreement. 
#  
# You may obtain the AllBinary Open License Version 1 legal agreement from 
# AllBinary or the root directory of AllBinary's AllBinary Platform repository. 
#  
# Created By: Travis Berthelot 
#   
# Generated Code Do Not Modify
# package org.allbinary.java.runtime.process.git

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


#Do not use this instead just skip target, build, Application paths.
class GitProcessHelper(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.io.file.directory.TrackedStrings import TrackedStrings
        self.trackedStrings = TrackedStrings.getInstance()
    

    @staticmethod
    def getInstance():
        return GitProcessHelper.instance
    

    def __init__(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        GitProcessHelper._init_fields(self)
        logUtil = LogUtil.getInstance()
        commonStrings = CommonStrings.getInstance()
        THIS_IS_SLOW = "This is slow consider path exclusion instead"
        logUtil.putF(THIS_IS_SLOW, self, commonStrings.CONSTRUCTOR)
    

    # throws IOException, InterruptedException
    def trackedFiles_j2(self, rootAsString, pathspec):
        from ab.java.util.List import List
        return self.trackedFiles(rootAsString, pathspec, ".java")
    

    # throws IOException, InterruptedException
    def trackedFiles_j3(self, rootAsString, pathspec, suffix):
        from ab.java.util.ArrayList import ArrayList
        from ab.java.util.List import List
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        process = ProcessBuilder(self.trackedStrings.GIT_COMMAND, self.trackedStrings.CHANGE_DIRECTORY_OPTION, rootAsString, self.trackedStrings.LIST_FILES_COMMAND, self.trackedStrings.SEP_BY_NULL_CHAR_INSTEAD_OF_NEW_LINE, self.trackedStrings.PATHSPEC_SEPARATOR, pathspec).redirectError(ProcessBuilder.Redirect.INHERIT).start()
        output = process.getInputStream().readAllBytes()
        exitCode = process.waitFor()
        if exitCode != 0:
            raise RuntimeError(unicode(StringMaker().append("git ls-files failed for ").append(rootAsString).append(" with exit code ").appendint(exitCode)))
        files = ArrayList()
        start = 0
        relativePath = None
        for index in range(0, len(output)):
            if output[index] == 0:
                relativePath = bytes(output, start, index - start, StandardCharsets.UTF_8).decode()
                if relativePath.endswith(suffix):
                    files.add(relativePath)
                start = index + 1
        return files

    def trackedFiles(self, *args):
        implementation = GitProcessHelper.__dict__.get("trackedFiles_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GitProcessHelper)(*args)
        return super(GitProcessHelper, self).trackedFiles(*args)
    

    def isTracked(self, file):
        from ab.java.io.File import File
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.AbFileNativeUtil import AbFileNativeUtil
        try:
            nativeFile = AbFileNativeUtil.get(file)
            parentFile = nativeFile.getParentFile()
            process = ProcessBuilder(self.trackedStrings.GIT_COMMAND, self.trackedStrings.CHANGE_DIRECTORY_OPTION, parentFile.getPath(), self.trackedStrings.LIST_FILES_COMMAND, self.trackedStrings.ERROR_UNMATCH_OPTION, self.trackedStrings.PATHSPEC_SEPARATOR, nativeFile.getName()).redirectErrorStream(True).start()
            process.getInputStream().readAllBytes()
            return process.waitFor() == 0
        except Exception as e:
            return False
# from java.io.File import File
# from java.io.IOException import IOException
# from java.nio.charset.StandardCharsets import StandardCharsets
# from java.util.ArrayList import ArrayList
# from java.util.List import List
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.AbFileNativeUtil import AbFileNativeUtil
# from org.allbinary.logic.io.file.directory.TrackedStrings import TrackedStrings
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonStrings import CommonStrings


def _GitProcessHelper_instance():
    return GitProcessHelper()

lazy_static(GitProcessHelper, "instance", _GitProcessHelper_instance)

