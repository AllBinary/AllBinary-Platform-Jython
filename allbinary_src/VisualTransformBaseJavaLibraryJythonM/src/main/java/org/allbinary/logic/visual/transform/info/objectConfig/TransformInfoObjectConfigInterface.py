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
# package org.allbinary.logic.visual.transform.info.objectConfig

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.data.tree.dom.document.mapping.DomDocumentMappingInterface import DomDocumentMappingInterface


# Java interface
@java_inherited_overloads
class TransformInfoObjectConfigInterface(DomDocumentMappingInterface):
    

    def containsView(self, transformInfoInterface):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        raise NotImplementedError()
    

    # throws Exception
    def getName(self):
        raise NotImplementedError()
    

    # throws Exception
    def getTransformsGroup(self, group):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
    

    # throws Exception
    def getTransforms(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
    

    # throws Exception
    def getParentTransforms(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
    

    # throws Exception
    def getGroupTransforms(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
    

    # throws Exception
    def getOutputTypeName(self):
        raise NotImplementedError()
    

    def setOutputTypeName(self, value):
        raise NotImplementedError()
    

    # throws Exception
    def getInputOutputTypeName(self):
        raise NotImplementedError()
    

    # throws Exception
    def getInputOutputTypeFile(self):
        raise NotImplementedError()
    

    # throws Exception
    def getImportUriPath(self):
        raise NotImplementedError()
    

    def toString(self):
        raise NotImplementedError()

    def __str__(self):
        return self.toString()
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface


