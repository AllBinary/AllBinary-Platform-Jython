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
# package org.allbinary.logic.system

from __future__ import absolute_import, division, print_function, unicode_literals



class SoftwareInformation(object):

    def _init_fields(self):
        if "name" not in vars(self): self.name = None
        if "shortName" not in vars(self): self.shortName = None
        if "version" not in vars(self): self.version = None
    

    def __init__(self, name, version, shortName):
        from ab.org.allbinary.KotlinUtil import KotlinUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        SoftwareInformation._init_fields(self)
        self.name = name
        self.version = version
        self.shortName = unicode(StringMaker().append(shortName).append(KotlinUtil.getShortName()))
    

    def getName(self):
        return self.name
    

    def getVersion(self):
        return self.version
    

    def toShortString(self):
        return self.shortName
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        NAME = "Name: "
        VERSION = "Version: "
        stringBuffer = StringMaker()
        stringBuffer.append(NAME)
        stringBuffer.append(self.getName())
        stringBuffer.append(CommonSeps.getInstance().SPACE)
        stringBuffer.append(VERSION)
        stringBuffer.append(self.getVersion())
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.KotlinUtil import KotlinUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps


