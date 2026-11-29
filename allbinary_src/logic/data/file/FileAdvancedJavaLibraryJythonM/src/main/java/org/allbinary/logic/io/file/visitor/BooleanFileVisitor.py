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

from ab.org.allbinary.logic.util.visitor.VisitorInterface import VisitorInterface


class BooleanFileVisitor(VisitorInterface):

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.commonStrings = CommonStrings.getInstance()
        if "filterStringBasicArrayList" not in vars(self): self.filterStringBasicArrayList = None
    

    def __init__(self, filterStringBasicArrayList):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        BooleanFileVisitor._init_fields(self)
        self.setFilterStringBasicArrayList(filterStringBasicArrayList)
        PreLogUtil.put("Filter BasicArrayList: " + unicode(self.getFilterStringBasicArrayList()), self, self.commonStrings.CONSTRUCTOR)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    def visit_j1_1(self, anyType):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        return self.visit(anyType)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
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
    

    def setFilterStringBasicArrayList(self, filterStringBasicArrayList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.filterStringBasicArrayList = filterStringBasicArrayList
    

    def visit_j2(self, file, fileNameString):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        return False

    def visit(self, *args):
        if len(args) == 1 and True:
            return BooleanFileVisitor.__dict__["visit_j1_1"].__get__(self, BooleanFileVisitor)(*args)
        if len(args) == 1:
            return BooleanFileVisitor.__dict__["visit_j1_2"].__get__(self, BooleanFileVisitor)(*args)
        implementation = BooleanFileVisitor.__dict__.get("visit_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, BooleanFileVisitor)(*args)
        return super(BooleanFileVisitor, self).visit(*args)
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList


