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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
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
    @java_hints(anyType="object", sourceId="int", key="int")
    def createEvent(anyType, sourceId, key):
        return GameKeyEvent(anyType, sourceId, 0, 0, key, False)
    

    @java_hints(anyType="object", sourceId="int", originalKey="int", gameActionKey="int", key="int", repeated="bool")
    def __init__(self, anyType, sourceId, originalKey, gameActionKey, key, repeated):
        GameKeyEvent._java_defaults(self)
        super(GameKeyEvent, self).__init__(anyType)
        GameKeyEvent._init_fields(self)
        self.sourceId = sourceId
        self.setOriginalKey(originalKey)
        self.key = key
        self.setGameActionKey(gameActionKey)
        self.setRepeatEvents(repeated)
    

    @java_hints(anyType="object")
    def init(self, anyType):
        self.setSource(anyType)
    

    @java_hints(repeated="bool")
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
    

    @java_hints(originalKey="int")
    def setOriginalKey(self, originalKey):
        self.originalKey = originalKey
    

    def getGameActionKey(self):
        return self.gameActionKey
    

    @java_hints(gameActionKey="int")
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

