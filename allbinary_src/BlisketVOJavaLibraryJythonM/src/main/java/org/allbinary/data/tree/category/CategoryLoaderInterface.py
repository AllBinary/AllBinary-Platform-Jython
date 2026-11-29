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
# package org.allbinary.data.tree.category

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.data.tree.category.CategoryModifierTreeInterface import CategoryModifierTreeInterface


# Java interface
@java_inherited_overloads
class CategoryLoaderInterface(CategoryModifierTreeInterface):
    

    def getDoc(self, categoryInterface):
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        from ab.org.w3c.dom.Document import Document
        raise NotImplementedError()
    

    def get(self, categoryInterface):
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        raise NotImplementedError()
    

    def getAll(self, categoryInterface):
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        raise NotImplementedError()
# from org.allbinary.business.category.CategoryInterface import CategoryInterface
# from org.w3c.dom.Document import Document


