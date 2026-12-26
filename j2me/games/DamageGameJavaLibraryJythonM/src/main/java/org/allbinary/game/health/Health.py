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
# package org.allbinary.game.health

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.health.HealthInterface import HealthInterface


class Health(HealthInterface):
    NULL_HEALTH = None
    NAME = "Health Resource"
    HEALTH_LABEL = "Health: "
    MAX_HEALTH_LABEL = " Max: "

    def _init_fields(self):
        if "health" not in vars(self): self.health = 0
        if "maxHealth" not in vars(self): self.maxHealth = 0
        self.healthListenerInterface = NullHealthListener.NULL_HEALTH_LISTENER
    

    @java_hints(maxHealth="int")
    def __init__(self, maxHealth):
        Health._init_fields(self)
        self.setMaxHealth(maxHealth)
        self.setHealth(maxHealth)
    

    @java_hints(ahealth="int")
    def heal(self, ahealth):
        newHealth = (_jw if [_jw for _jw in (self.getHealth() + ahealth,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        if newHealth > self.getMaxHealth():
            self.setHealth(self.getMaxHealth())
        else:
            self.setHealth(newHealth)
    

    def healMax(self):
        self.setHealth(self.getMaxHealth())
    

    def isDamaged(self):
        if self.getHealth() != self.getMaxHealth():
            return True
        else:
            return False
    

    @java_hints(ahealth="int")
    def damage(self, ahealth):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        if ahealth < 0:
            stringBuffer = StringMaker()
            stringBuffer.append("******* Trying to heal when damaging. Damage: ")
            stringBuffer.appendint(ahealth)
            stringBuffer.append(CommonSeps.getInstance().SPACE)
            stringBuffer.append(unicode(self))
            ForcedLogUtil.log(unicode(stringBuffer), self)
            return
        health = (_jw if [_jw for _jw in (self.getHealth() - ahealth,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        self.setHealth(health)
    

    def isAlive(self):
        if self.getHealth() <= 0:
            return False
        else:
            return True
    

    def getMaxHealth(self):
        return self.maxHealth
    

    @java_hints(maxHealth="int")
    def setMaxHealth(self, maxHealth):
        self.maxHealth = maxHealth
    

    @java_hints(health="int")
    def setHealth(self, health):
        if health > self.getMaxHealth():
            self.health = self.getMaxHealth()
        elif health < 0:
            self.health = 0
        else:
            self.health = health
        if self.healthListenerInterface is not None:
            self.healthListenerInterface.onHealthChange()
    

    def getHealth(self):
        return self.health
    

    @java_hints(healthGraphic="HealthListenerInterface")
    def addListener(self, healthGraphic):
        self.healthListenerInterface = healthGraphic
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(Health.HEALTH_LABEL)
        stringBuffer.appendint(self.health)
        stringBuffer.append(Health.MAX_HEALTH_LABEL)
        stringBuffer.appendint(self.maxHealth)
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps
from ab.org.allbinary.game.health.NullHealthListener import NullHealthListener


def _Health_NULL_HEALTH():
    return Health(0)

lazy_static(Health, "NULL_HEALTH", _Health_NULL_HEALTH)

