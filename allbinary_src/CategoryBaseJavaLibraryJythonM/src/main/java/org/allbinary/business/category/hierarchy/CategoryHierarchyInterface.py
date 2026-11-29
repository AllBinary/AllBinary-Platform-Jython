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
# package org.allbinary.business.category.hierarchy

from __future__ import absolute_import, division, print_function, unicode_literals



# Java interface
class CategoryHierarchyInterface(object):
    

    def getLevel(self):
        raise NotImplementedError()
    

    def getLevelString(self):
        raise NotImplementedError()
    

    def getRoot(self):
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        raise NotImplementedError()
    

    def getParent(self):
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        raise NotImplementedError()
    

    def setLevel(self, level):
        raise NotImplementedError()
    

    def setRoot(self, categoryInterface):
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        raise NotImplementedError()
    

    def setParent(self, categoryInterface):
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        raise NotImplementedError()
# from org.allbinary.business.category.CategoryInterface import CategoryInterface


