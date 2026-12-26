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
# package org.allbinary.input.automation.module.game.skill

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class GameSkill(object):
    hashMap = None

    def _init_fields(self):
        if "gameSkillType" not in vars(self): self.gameSkillType = None
        if "extra" not in vars(self): self.extra = None
        if "time" not in vars(self): self.time = 0
        if "vector" not in vars(self): self.vector = None
        self.GAME_SKILL_LABEL = "GameSkill: "
        self.EXTRA_LABEL = "Extra: "
        self.TIME_LABEL = "Time: "
    

    @java_hints(gameSkillType="GameSkillType", extra="str", time="int")
    def __init__(self, gameSkillType, extra, time):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        GameSkill._init_fields(self)
        self.setGameSkillType(gameSkillType)
        self.setExtra(extra)
        self.setTime(time)
        self.vector = BasicArrayListD()
        GameSkill.hashMap.put(unicode(StringMaker().append(self.getGameSkillType().getName()).append(CommonSeps.getInstance().SPACE).append(extra)), self)
    

    def getGameSkillType(self):
        return self.gameSkillType
    

    @java_hints(gameSkillType="GameSkillType")
    def setGameSkillType(self, gameSkillType):
        self.gameSkillType = gameSkillType
    

    def getExtra(self):
        return self.extra
    

    @java_hints(extra="str")
    def setExtra(self, extra):
        self.extra = extra
    

    def getTime(self):
        return self.time
    

    @java_hints(time="int")
    def setTime(self, time):
        self.time = time
    

    @java_hints(gameSkillPropertyInterface="GameSkillPropertyInterface")
    def addProperty(self, gameSkillPropertyInterface):
        self.vector.add(gameSkillPropertyInterface)
    

    def getProperties(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.vector
    

    @staticmethod
    @java_hints(gameSkillType="GameSkillType", extra="str")
    def getInstance(gameSkillType, extra):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        return GameSkill.hashMap.get(unicode(StringMaker().append(gameSkillType.getName()).append(CommonSeps.getInstance().SPACE).append(extra)))
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        commonSeps = CommonSeps.getInstance()
        stringBuffer = StringMaker()
        stringBuffer.append(self.GAME_SKILL_LABEL)
        stringBuffer.append(unicode(self.getGameSkillType()))
        stringBuffer.append(commonSeps.SPACE)
        stringBuffer.append(self.EXTRA_LABEL)
        stringBuffer.append(self.getExtra())
        stringBuffer.append(commonSeps.SPACE)
        stringBuffer.append(self.TIME_LABEL)
        stringBuffer.appendlong(self.getTime())
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps


def _GameSkill_hashMap():
    from ab.java.util.HashMap import HashMap
    from ab.org.allbinary.logic.StdUtil import StdUtil
    return StdUtil.getInstance().createHashMap()

lazy_static(GameSkill, "hashMap", _GameSkill_hashMap)

