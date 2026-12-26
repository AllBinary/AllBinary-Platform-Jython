# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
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
# package org.allbinary.logic.io.file.directory

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.System import System
from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.org.allbinary.logic.io.file.visitor.IncludeFileExtensionsBooleanFileVisitor import IncludeFileExtensionsBooleanFileVisitor


@java_inherited_overloads
class DirectoryOrIncludeFileExtensionAndTrackedBooleanFileVisitor(IncludeFileExtensionsBooleanFileVisitor):
    def _java_defaults(self):
        vars(self).setdefault("trackedStrings", None)
        vars(self).setdefault("gitProcessHelper", None)
        vars(self).setdefault("includesString", None)

    def _init_fields(self):
        from ab.org.allbinary.java.runtime.process.git.GitProcessHelper import GitProcessHelper
        self.trackedStrings = TrackedStrings.getInstance()
        self.gitProcessHelper = GitProcessHelper.getInstance()
        if "includesString" not in vars(self): self.includesString = None

    def __init__(self, *args):
        if len(args) == 1:
            DirectoryOrIncludeFileExtensionAndTrackedBooleanFileVisitor._constructor1(self, *args)
        elif len(args) == 2:
            DirectoryOrIncludeFileExtensionAndTrackedBooleanFileVisitor._constructor2(self, *args)
    

    @java_hints(filterStringBasicArrayList="BasicArrayList")
    def _constructor1(self, filterStringBasicArrayList):
        DirectoryOrIncludeFileExtensionAndTrackedBooleanFileVisitor._java_defaults(self)
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        super(DirectoryOrIncludeFileExtensionAndTrackedBooleanFileVisitor, self).__init__(filterStringBasicArrayList)
        DirectoryOrIncludeFileExtensionAndTrackedBooleanFileVisitor._init_fields(self)
        self.includesString = None
    

    @java_hints(filterStringBasicArrayList="BasicArrayList", includesString="str")
    def _constructor2(self, filterStringBasicArrayList, includesString):
        DirectoryOrIncludeFileExtensionAndTrackedBooleanFileVisitor._java_defaults(self)
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        super(DirectoryOrIncludeFileExtensionAndTrackedBooleanFileVisitor, self).__init__(filterStringBasicArrayList)
        DirectoryOrIncludeFileExtensionAndTrackedBooleanFileVisitor._init_fields(self)
        self.includesString = includesString
    

    @java_hints(file="AbFile")
    def visit_j1(self, file):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        if java_predicate(file, "isDirectory"):
            return True
        if self.includesString is None or file.getAbsolutePath().find(self.includesString) >= 0:
            return java_super_call(super(DirectoryOrIncludeFileExtensionAndTrackedBooleanFileVisitor, self), "visit", file)
        else:
            return False
    

    @java_hints(file="AbFile", fileNameString="str")
    def visit_j2(self, file, fileNameString):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        filePath = file.getPath()
        if java_super_call(super(DirectoryOrIncludeFileExtensionAndTrackedBooleanFileVisitor, self), "visit", file, fileNameString):
            if not ((self.trackedStrings.APPLICATION in filePath) or (self.trackedStrings.APP in filePath) or (self.trackedStrings.HTML_TEMP in filePath)):
                if not ((self.trackedStrings.TARGET_PATH_WINDOWS in filePath) or (self.trackedStrings.TARGET_PATH_UNIX in filePath)):
                    if self.gitProcessHelper.isTracked(file):
                        return True
                    else:
                        pass
                else:
                    pass
            else:
                pass
        return False

    def visit(self, *args):
        implementation = DirectoryOrIncludeFileExtensionAndTrackedBooleanFileVisitor.__dict__.get("visit_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, DirectoryOrIncludeFileExtensionAndTrackedBooleanFileVisitor)(*args)
        return super(DirectoryOrIncludeFileExtensionAndTrackedBooleanFileVisitor, self).visit(*args)
    

    @staticmethod
    @java_hints(args="list[str]")
    def main(args):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.CommonDataFileStrings import CommonDataFileStrings
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        commonFileStrings = CommonDataFileStrings.getInstance()
        list_ = BasicArrayListD()
        list_.add(commonFileStrings.JAVA)
        filePath = "G:\\mnt\\bc\\mydev\\games\\ZeptoRacer\\platform\\j2se\\ZeptoRacerStaticPathsJ2SEM\\target\\dependency\\org\\allbinary\\logic\\system\\security\\licensing\\ZeptoRacerPCClientInformation.java"
        result = java_unbox(DirectoryOrIncludeFileExtensionAndTrackedBooleanFileVisitor(list_).visit(AbFile.createAbFileFromRawPath(filePath)))
        print((filePath if filePath is not None else "null") + " is Tracked: " + java_str(result))
# from org.allbinary.java.runtime.process.git.GitProcessHelper import GitProcessHelper
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.CommonDataFileStrings import CommonDataFileStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
from ab.org.allbinary.logic.io.file.directory.TrackedStrings import TrackedStrings


