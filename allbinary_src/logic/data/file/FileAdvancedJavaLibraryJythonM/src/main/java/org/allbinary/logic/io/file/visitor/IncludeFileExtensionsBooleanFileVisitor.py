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
# package org.allbinary.logic.io.file.visitor

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.io.file.visitor.BooleanFileVisitor import BooleanFileVisitor


@java_inherited_overloads
class IncludeFileExtensionsBooleanFileVisitor(BooleanFileVisitor):
    

    @java_hints(filterStringBasicArrayList="BasicArrayList")
    def __init__(self, filterStringBasicArrayList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        super(IncludeFileExtensionsBooleanFileVisitor, self).__init__(filterStringBasicArrayList)
    

    @java_hints(file="AbFile")
    def visit_j1(self, file):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        if self.getFilterStringBasicArrayList().size() == 0:
            return False
        return java_super_call(super(IncludeFileExtensionsBooleanFileVisitor, self), "visit", file)
    

    @java_hints(file="AbFile", fileNameString="str")
    def visit_j2(self, file, fileNameString):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        fileNameAndExtension = file.getPath()
        if len(fileNameAndExtension) > len(fileNameString):
            startIndex = (_jw if [_jw for _jw in (len(fileNameAndExtension) - len(fileNameString),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            fileName = java_substring(fileNameAndExtension, startIndex)
            if java_compare_to(fileName, fileNameString) == 0:
                return True
        return False

    def visit(self, *args):
        implementation = IncludeFileExtensionsBooleanFileVisitor.__dict__.get("visit_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, IncludeFileExtensionsBooleanFileVisitor)(*args)
        return super(IncludeFileExtensionsBooleanFileVisitor, self).visit(*args)
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.util.BasicArrayList import BasicArrayList


