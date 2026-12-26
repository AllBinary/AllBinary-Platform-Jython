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

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.logic.util.visitor.VisitorInterface import VisitorInterface


class DirectoryBooleanFileVisitor(VisitorInterface):
    

    def __init__(self):
        pass
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(anyType="object")
    def visit_j1_1(self, anyType):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        return (getattr(self, "visit_j1_2", self.visit) if type(self).__name__ == "DirectoryBooleanFileVisitor" else self.visit)(anyType)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(file="AbFile")
    def visit_j1_2(self, file):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        if java_predicate(file, "isDirectory"):
            return True
        return False

    def visit(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "AbFile" for base in type(args[0]).__mro__)):
            return DirectoryBooleanFileVisitor.__dict__["visit_j1_2"].__get__(self, DirectoryBooleanFileVisitor)(*args)
        if len(args) == 1:
            return DirectoryBooleanFileVisitor.__dict__["visit_j1_1"].__get__(self, DirectoryBooleanFileVisitor)(*args)
        implementation = DirectoryBooleanFileVisitor.__dict__.get("visit_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, DirectoryBooleanFileVisitor)(*args)
        return super(DirectoryBooleanFileVisitor, self).visit(*args)
# from org.allbinary.logic.io.file.AbFile import AbFile


