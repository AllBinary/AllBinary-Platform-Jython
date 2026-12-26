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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class TransformInfoProperties(object):

    def _init_fields(self):
        if "name" not in vars(self): self.name = None
        if "label" not in vars(self): self.label = None
        if "description" not in vars(self): self.description = None
        if "objectFileName" not in vars(self): self.objectFileName = None
        if "objectConfigFileName" not in vars(self): self.objectConfigFileName = None
        if "templateFileName" not in vars(self): self.templateFileName = None
    

    @java_hints(name="str", label="str", description="str", objectFileName="str", objectConfigFileName="str", templateFileName="str")
    def __init__(self, name, label, description, objectFileName, objectConfigFileName, templateFileName):
        TransformInfoProperties._init_fields(self)
        self.name = name
        self.label = label
        self.description = description
        self.objectFileName = objectFileName
        self.templateFileName = templateFileName
        self.objectConfigFileName = objectConfigFileName
    

    @java_hints(value="str")
    def setName(self, value):
        self.name = value
    

    @java_hints(value="str")
    def setDescription(self, value):
        self.description = value
    

    @java_hints(value="str")
    def setViewFile(self, value):
        self.objectFileName = value
    

    @java_hints(value="str")
    def setTemplateFile(self, value):
        self.templateFileName = value
    

    @java_hints(value="str")
    def setObjectConfigFile(self, value):
        self.objectConfigFileName = value
    

    def getName(self):
        return self.name
    

    def getLabel(self):
        return self.label
    

    def getDescription(self):
        return self.description
    

    def getViewFile(self):
        return self.objectFileName
    

    def getTemplateFile(self):
        return self.templateFileName
    

    def getObjectConfigFile(self):
        return self.objectConfigFileName


