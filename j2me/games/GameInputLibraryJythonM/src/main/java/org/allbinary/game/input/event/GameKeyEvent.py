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
# package org.allbinary.game.input.event

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


@java_inherited_overloads
class GameKeyEvent(AllBinaryEventObject):
    NONE = None
    def _java_defaults(self):
        vars(self).setdefault("sourceId", 0)
        vars(self).setdefault("repeated", False)
        vars(self).setdefault("key", 0)
        vars(self).setdefault("gameActionKey", 0)
        vars(self).setdefault("originalKey", 0)

    def _init_fields(self):
        if "sourceId" not in vars(self): self.sourceId = 0
        if "repeated" not in vars(self): self.repeated = False
        if "key" not in vars(self): self.key = 0
        if "gameActionKey" not in vars(self): self.gameActionKey = 0
        if "originalKey" not in vars(self): self.originalKey = 0
    

    @staticmethod
    def createEvent(anyType, sourceId, key):
        return GameKeyEvent(anyType, sourceId, 0, 0, key, False)
    

    def __init__(self, anyType, sourceId, originalKey, gameActionKey, key, repeated):
        GameKeyEvent._java_defaults(self)
        super(GameKeyEvent, self).__init__(anyType)
        GameKeyEvent._init_fields(self)
        self.sourceId = sourceId
        self.setOriginalKey(originalKey)
        self.key = key
        self.setGameActionKey(gameActionKey)
        self.setRepeatEvents(repeated)
    

    def init(self, anyType):
        self.setSource(anyType)
    

    def setRepeatEvents(self, repeated):
        self.repeated = repeated
    

    def hasRepeatEvents(self):
        return self.repeated
    

    def getKey(self):
        return self.key
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append("\nKey: ")
        stringBuffer.appendint(self.getKey())
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
    

    def getOriginalKey(self):
        return self.originalKey
    

    def setOriginalKey(self, originalKey):
        self.originalKey = originalKey
    

    def getGameActionKey(self):
        return self.gameActionKey
    

    def setGameActionKey(self, gameActionKey):
        self.gameActionKey = gameActionKey
    

    def getSourceId(self):
        return self.sourceId
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.string.StringMaker import StringMaker


def _GameKeyEvent_NONE():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return GameKeyEvent(NullUtil.getInstance().NULL_OBJECT, -1, -1, -1, -1, False)

lazy_static(GameKeyEvent, "NONE", _GameKeyEvent_NONE)

