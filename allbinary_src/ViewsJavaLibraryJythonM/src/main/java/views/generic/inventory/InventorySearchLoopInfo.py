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
# package views.generic.inventory

from __future__ import absolute_import, division, print_function, unicode_literals



class InventorySearchLoopInfo(object):

    def _init_fields(self):
        self.lastPage = -1
        self.currentPage = -1
        self.numberOfResultsOnCurrentPage = 0
        self.numberOfResults = 0
        self.CURRENT = "current: "
        self.NUM = " num: "
        self.LAST = " last: "

    def __init__(self):
        InventorySearchLoopInfo._init_fields(self)
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(self.CURRENT)
        stringBuffer.appendint(self.currentPage)
        stringBuffer.append(self.NUM)
        stringBuffer.appendint(self.numberOfResults)
        stringBuffer.append(self.LAST)
        stringBuffer.appendint(self.lastPage)
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.string.StringMaker import StringMaker


