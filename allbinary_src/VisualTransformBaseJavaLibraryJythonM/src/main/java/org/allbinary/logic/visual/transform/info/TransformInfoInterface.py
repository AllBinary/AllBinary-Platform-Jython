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
# package org.allbinary.logic.visual.transform.info

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.data.tables.TableMappingInterface import TableMappingInterface


# Java interface
@java_inherited_overloads
class TransformInfoInterface(TableMappingInterface):
    

    def log(self):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(hashMap="HashMap")
    def override(self, hashMap):
        from ab.java.util.HashMap import HashMap
        raise NotImplementedError()
    

    def getName(self):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setStoreName(self, value):
        raise NotImplementedError()
    

    def getStoreName(self):
        raise NotImplementedError()
    

    def getObjectFile(self):
        raise NotImplementedError()
    

    def getObject(self):
        raise NotImplementedError()
    

    # throws Exception
    def getTemplateFilePath(self):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        raise NotImplementedError()
    

    def getTemplateFile(self):
        raise NotImplementedError()
    

    def getTemplate(self):
        raise NotImplementedError()
    

    # throws Exception
    def getDataFilePath(self):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        raise NotImplementedError()
    

    def getDataFile(self):
        raise NotImplementedError()
    

    # throws Exception
    def getDataDocument(self):
        from ab.org.w3c.dom.Document import Document
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setName(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setObjectFile(self, value):
        raise NotImplementedError()
    

    @java_hints(anyType="object")
    def setObject(self, anyType):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(transformInfoObjectConfigInterface="TransformInfoObjectConfigInterface")
    def setObjectConfigInterface(self, transformInfoObjectConfigInterface):
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigInterface import TransformInfoObjectConfigInterface
        raise NotImplementedError()
    

    # throws Exception
    def getObjectConfigInterface(self):
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigInterface import TransformInfoObjectConfigInterface
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setTemplateFile(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setTemplate(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setDataFile(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setData(self, value):
        raise NotImplementedError()
    

    def setChild(self):
        raise NotImplementedError()
    

    def isChild(self):
        raise NotImplementedError()
# from java.util.HashMap import HashMap
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigInterface import TransformInfoObjectConfigInterface
# from org.w3c.dom.Document import Document


