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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class GameSkillType(object):
    MANA = None
    REPLENISH = None
    TIMED = None
    ATTACK = None
    TRANSPORT = None

    def _init_fields(self):
        self.SPELL_GAME_SKILL_TYPE = "SpellGameSkillType: "
        if "name" not in vars(self): self.name = None
    

    def __init__(self, name):
        GameSkillType._init_fields(self)
        self.setName(name)
    

    def getName(self):
        return self.name
    

    def setName(self, name):
        self.name = name
    

    def toString(self):
        return self.SPELL_GAME_SKILL_TYPE + self.getName()

    def __str__(self):
        return self.toString()


def _GameSkillType_MANA():
    return GameSkillType("Mana")

lazy_static(GameSkillType, "MANA", _GameSkillType_MANA)

def _GameSkillType_REPLENISH():
    return GameSkillType("Replenish")

lazy_static(GameSkillType, "REPLENISH", _GameSkillType_REPLENISH)

def _GameSkillType_TIMED():
    return GameSkillType("Timed")

lazy_static(GameSkillType, "TIMED", _GameSkillType_TIMED)

def _GameSkillType_ATTACK():
    return GameSkillType("Attack")

lazy_static(GameSkillType, "ATTACK", _GameSkillType_ATTACK)

def _GameSkillType_TRANSPORT():
    return GameSkillType("Transport")

lazy_static(GameSkillType, "TRANSPORT", _GameSkillType_TRANSPORT)

