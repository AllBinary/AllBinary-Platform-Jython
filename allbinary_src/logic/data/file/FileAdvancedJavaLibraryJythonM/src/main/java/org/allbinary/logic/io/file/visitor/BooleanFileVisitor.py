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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.util.visitor.VisitorInterface import VisitorInterface


class BooleanFileVisitor(VisitorInterface):

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.commonStrings = CommonStrings.getInstance()
        if "filterStringBasicArrayList" not in vars(self): self.filterStringBasicArrayList = None
    

    @java_hints(filterStringBasicArrayList="BasicArrayList")
    def __init__(self, filterStringBasicArrayList):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        BooleanFileVisitor._init_fields(self)
        self.setFilterStringBasicArrayList(filterStringBasicArrayList)
        PreLogUtil.put("Filter BasicArrayList: " + (_js if [_js for _js in (unicode(self.getFilterStringBasicArrayList()),)][0] is not None else "null"), self, self.commonStrings.CONSTRUCTOR)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(anyType="object")
    def visit_j1_1(self, anyType):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        return (getattr(self, "visit_j1_2", self.visit) if type(self).__name__ == "BooleanFileVisitor" else self.visit)(anyType)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(file="AbFile")
    def visit_j1_2(self, file):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        list_ = self.getFilterStringBasicArrayList()
        size = list_.size()
        nextFileFilterString = None
        for index in range(0, size):
            nextFileFilterString = list_.get(index)
            if self.visit(file, nextFileFilterString):
                return True
        return False
    

    def getFilterStringBasicArrayList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.filterStringBasicArrayList
    

    @java_hints(filterStringBasicArrayList="BasicArrayList")
    def setFilterStringBasicArrayList(self, filterStringBasicArrayList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.filterStringBasicArrayList = filterStringBasicArrayList
    

    @java_hints(file="AbFile", fileNameString="str")
    def visit_j2(self, file, fileNameString):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        return False

    def visit(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "AbFile" for base in type(args[0]).__mro__)):
            return BooleanFileVisitor.__dict__["visit_j1_2"].__get__(self, BooleanFileVisitor)(*args)
        if len(args) == 1:
            return BooleanFileVisitor.__dict__["visit_j1_1"].__get__(self, BooleanFileVisitor)(*args)
        implementation = BooleanFileVisitor.__dict__.get("visit_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, BooleanFileVisitor)(*args)
        return super(BooleanFileVisitor, self).visit(*args)
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList


