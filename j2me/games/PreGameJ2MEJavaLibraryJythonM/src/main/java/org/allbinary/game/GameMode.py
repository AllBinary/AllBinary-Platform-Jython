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
# package org.allbinary.game

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class GameMode(object):
    NONE = None
    SERVER = None
    CLIENT = None

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.name = StringUtil.getInstance().EMPTY_STRING
    

    def __init__(self, name):
        GameMode._init_fields(self)
        self.setName(name)
    

    def setName(self, name):
        self.name = name
    

    def getName(self):
        return self.name
    

    def toString(self):
        return self.getName()

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.string.StringUtil import StringUtil


def _GameMode_NONE():
    from ab.org.allbinary.logic.string.StringUtil import StringUtil
    return GameMode(StringUtil.getInstance().NULL_STRING)

lazy_static(GameMode, "NONE", _GameMode_NONE)

def _GameMode_SERVER():
    return GameMode("Server")

lazy_static(GameMode, "SERVER", _GameMode_SERVER)

def _GameMode_CLIENT():
    return GameMode("Client")

lazy_static(GameMode, "CLIENT", _GameMode_CLIENT)

