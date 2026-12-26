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
# package org.allbinary.input.automation.module.generic.configuration.profile

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.input.automation.module.generic.configuration.profile.GenericProfileDataWorkerTypeInterface import GenericProfileDataWorkerTypeInterface


class GenericProfileDataWorkerType(GenericProfileDataWorkerTypeInterface):
    hashMap = None
    SAVED_CAPTURE = None
    SCREEN_CAPTURE = None
    COMPARISON = None
    MOTION = None

    def _init_fields(self):
        if "name" not in vars(self): self.name = None
    

    @java_hints(name="str")
    def __init__(self, name):
        GenericProfileDataWorkerType._init_fields(self)
        self.setName(name)
        GenericProfileDataWorkerType.hashMap.put(self.getName(), self)
    

    def getName(self):
        return self.name
    

    @java_hints(name="str")
    def setName(self, name):
        self.name = name
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.GenericProfileDataWorkerData import GenericProfileDataWorkerData
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = ModDomHelper.createTextNode(document, GenericProfileDataWorkerData.NAME, self.name)
        return node
    

    def toString(self):
        return "GenericProfileDataWorkerType: " + (_js if [_js for _js in (self.getName(),)][0] is not None else "null")

    def __str__(self):
        return self.toString()
    

    @staticmethod
    @java_hints(node="Node")
    def getInstance(node):
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.w3c.dom.Node import Node
        name = DomNodeHelper.getTextNodeValue(node)
        return GenericProfileDataWorkerType.hashMap.get(name)
# from java.util.HashMap import HashMap
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.input.media.image.InputImageType import InputImageType
# from org.allbinary.logic.StdUtil import StdUtil
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


def _GenericProfileDataWorkerType_hashMap():
    from ab.java.util.HashMap import HashMap
    from ab.org.allbinary.logic.StdUtil import StdUtil
    return StdUtil.getInstance().createHashMap()

lazy_static(GenericProfileDataWorkerType, "hashMap", _GenericProfileDataWorkerType_hashMap)

def _GenericProfileDataWorkerType_SAVED_CAPTURE():
    from ab.org.allbinary.input.automation.module.generic.configuration.profile.SavedCaptureGenericProfileDataWorkerType import SavedCaptureGenericProfileDataWorkerType
    return SavedCaptureGenericProfileDataWorkerType.SAVED_CAPTURE

lazy_static(GenericProfileDataWorkerType, "SAVED_CAPTURE", _GenericProfileDataWorkerType_SAVED_CAPTURE)

def _GenericProfileDataWorkerType_SCREEN_CAPTURE():
    from ab.org.allbinary.input.media.image.InputImageType import InputImageType
    return GenericProfileDataWorkerType("Screen " + java_str(InputImageType.CAPTURE.getName()))

lazy_static(GenericProfileDataWorkerType, "SCREEN_CAPTURE", _GenericProfileDataWorkerType_SCREEN_CAPTURE)

def _GenericProfileDataWorkerType_COMPARISON():
    from ab.org.allbinary.input.media.image.InputImageType import InputImageType
    return GenericProfileDataWorkerType(InputImageType.COMPARISON.getName())

lazy_static(GenericProfileDataWorkerType, "COMPARISON", _GenericProfileDataWorkerType_COMPARISON)

def _GenericProfileDataWorkerType_MOTION():
    from ab.org.allbinary.input.media.image.InputImageType import InputImageType
    return GenericProfileDataWorkerType(InputImageType.MOTION.getName())

lazy_static(GenericProfileDataWorkerType, "MOTION", _GenericProfileDataWorkerType_MOTION)

