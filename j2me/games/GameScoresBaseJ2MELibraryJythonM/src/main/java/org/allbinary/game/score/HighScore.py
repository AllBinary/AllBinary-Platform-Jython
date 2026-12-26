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
# package org.allbinary.game.score

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class HighScore(object):

    def _init_fields(self):
        if "id" not in vars(self): self.id = 0
        if "name" not in vars(self): self.name = None
        if "gameInfo" not in vars(self): self.gameInfo = None
        if "score" not in vars(self): self.score = 0
        if "scoreString" not in vars(self): self.scoreString = None
    

    @java_hints(id="int", name="str", gameInfo="GameInfo", score="long")
    def __init__(self, id, name, gameInfo, score):
        from ab.org.allbinary.game.GameInfo import GameInfo
        HighScore._init_fields(self)
        self.id = id
        self.name = name
        self.gameInfo = gameInfo
        self.score = score
        self.scoreString = unicode(self.score)
    

    def getId(self):
        return self.id
    

    def getName(self):
        return self.name
    

    def getScore(self):
        return self.score
    

    # throws Exception
    def getAsBytes(self):
        from ab.java.io.ByteArrayOutputStream import ByteArrayOutputStream
        from ab.java.io.DataOutputStream import DataOutputStream
        byteArrayOutputStream = ByteArrayOutputStream()
        outputStream = DataOutputStream(byteArrayOutputStream)
        outputStream.writeUTF(self.getName())
        outputStream.writeLong(self.getScore())
        return byteArrayOutputStream.toByteArray()
    

    def getGameInfo(self):
        from ab.org.allbinary.game.GameInfo import GameInfo
        return self.gameInfo
    

    def getScoreString(self):
        return self.scoreString
    

    @java_hints(name="str")
    def setName(self, name):
        self.name = name
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        commonSeps = CommonSeps.getInstance()
        return unicode(StringMaker().append(self.name).append(commonSeps.COLON).appendlong(self.score).append(commonSeps.FORWARD_SLASH).append(self.scoreString))

    def __str__(self):
        return self.toString()
# from java.io.ByteArrayOutputStream import ByteArrayOutputStream
# from java.io.DataOutputStream import DataOutputStream
# from org.allbinary.game.GameInfo import GameInfo
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps


