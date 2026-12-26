# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2002 AllBinary 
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

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
# from java.io.FileFilter import FileFilter
from ab.org.allbinary.logic.util.visitor.VisitorInterface import VisitorInterface


class DirectoryFileVisitor(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(VisitorInterface, FileFilter))
    

    def __init__(self):
        pass
    

    @java_hints(arg0="File")
    def accept(self, arg0):
        from ab.java.io.File import File
        return (self.visit(arg0))
    

    @java_hints(anyType="object")
    def visit(self, anyType):
        from ab.java.io.File import File
        file = anyType
        index = 1
        aFile = file.getParentFile()
        while ([aFile for aFile in (aFile.getParentFile(),)][0]) is not None:
            index = index + 1 if index != 2147483647 else -2147483648
        if java_predicate(file, "isDirectory") and index < 5:
            return True
        return False
# from java.io.File import File


