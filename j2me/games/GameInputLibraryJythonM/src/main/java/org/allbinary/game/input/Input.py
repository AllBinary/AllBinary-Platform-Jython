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
# package org.allbinary.game.input

from __future__ import absolute_import, division, print_function, unicode_literals



class Input(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        if "id" not in vars(self): self.id = 0
        self.name = StringUtil.getInstance().EMPTY_STRING
    

    def __init__(self, id, name):
        Input._init_fields(self)
        self.setId(id)
        self.setName(name)
    

    def getId(self):
        return self.id
    

    def setId(self, key):
        self.id = key
    

    def getName(self):
        return self.name
    

    def setName(self, keyName):
        self.name = keyName
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append("Name: ")
        stringBuffer.append(self.getName())
        stringBuffer.append(" Id: ")
        stringBuffer.appendint(self.getId())
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil


