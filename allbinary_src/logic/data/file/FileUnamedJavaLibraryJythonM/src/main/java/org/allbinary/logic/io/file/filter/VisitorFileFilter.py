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
# package org.allbinary.logic.io.file.filter

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
# from java.io.FileFilter import FileFilter


class VisitorFileFilter(FileFilter):

    def _init_fields(self):
        if "booleanVisitorInterface" not in vars(self): self.booleanVisitorInterface = None
    

    @java_hints(booleanVisitorInterface="VisitorInterface")
    def __init__(self, booleanVisitorInterface):
        from ab.org.allbinary.logic.util.visitor.VisitorInterface import VisitorInterface
        VisitorFileFilter._init_fields(self)
        self.booleanVisitorInterface = booleanVisitorInterface
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(file="File")
    def accept_j1_1(self, file):
        from ab.java.io.File import File
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.FileWrapperUtil import FileWrapperUtil
        abFile = FileWrapperUtil.wrapFile(file)
        isFileAcceptable = (self.booleanVisitorInterface.visit(abFile))
        return isFileAcceptable or java_predicate(file, "isDirectory")
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(file="AbFile")
    def accept_j1_2(self, file):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        isFileAcceptable = (self.booleanVisitorInterface.visit(file))
        return isFileAcceptable or java_predicate(file, "isDirectory")

    def accept(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "File" for base in type(args[0]).__mro__)):
            return VisitorFileFilter.__dict__["accept_j1_1"].__get__(self, VisitorFileFilter)(*args)
        if len(args) == 1:
            return VisitorFileFilter.__dict__["accept_j1_2"].__get__(self, VisitorFileFilter)(*args)
        implementation = VisitorFileFilter.__dict__.get("accept_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, VisitorFileFilter)(*args)
        return super(VisitorFileFilter, self).accept(*args)
# from java.io.File import File
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.FileWrapperUtil import FileWrapperUtil
# from org.allbinary.logic.util.visitor.VisitorInterface import VisitorInterface


