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
# package org.allbinary.logic.system.loader

from __future__ import absolute_import, division, print_function, unicode_literals

import gc
from ab.java.lang.ClassLoader import ClassLoader


class NativeLibraryHelperWrapper(object):

    def _init_fields(self):
        if "libraryName" not in vars(self): self.libraryName = None
        if "loader" not in vars(self): self.loader = None
        if "anyType" not in vars(self): self.anyType = None
    

    def __init__(self, libraryName):
        NativeLibraryHelperWrapper._init_fields(self)
        self.setLibraryName(libraryName)
    

    # throws Exception
    def load(self):
        from ab.org.allbinary.logic.system.loader.NativeLibraryClassLoader import NativeLibraryClassLoader
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        params = [None] * (1)
        params[0] = self.getLibraryName()
        classes = [None] * (1)
        classes[0] = type(self.getLibraryName())
        self.loader = NativeLibraryClassLoader(__import__("ab.java.lang.ClassLoader", fromlist=["ClassLoader"]).ClassLoader.getSystemClassLoader())
        myClass = self.loader.loadClass("dynamic.NativeLibraryHelper")
        constructor = myClass.getConstructor(classes)
        self.anyType = constructor.newInstance(params)
        commonStrings = CommonStrings.getInstance()
        method = type(self.anyType).getMethod(commonStrings.LOAD, None)
        method.invoke(self.anyType, None)
    

    def unload(self):
        self.anyType = None
        self.loader = None
        gc.collect()
        gc.collect()
    

    def toString(self):
        return "Library: " + unicode(self.getLibraryName())

    def __str__(self):
        return self.toString()
    

    def getLibraryName(self):
        return self.libraryName
    

    def setLibraryName(self, libraryName):
        self.libraryName = libraryName
# from java.lang.reflect.Constructor import Constructor
# from java.lang.reflect.Method import Method
# from org.allbinary.string.CommonStrings import CommonStrings


