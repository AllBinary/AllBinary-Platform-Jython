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
# package org.allbinary.game.combat.weapon

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.combat.weapon.SimpleWeaponProperties import SimpleWeaponProperties


@java_inherited_overloads
class WeaponProperties(SimpleWeaponProperties):
    NULL_WEAPON_PROPERTIES = None
    messageSent = False
    DAMAGE = "Damage: "
    RANGE = "Range: "
    RELOAD = "Reload: "
    def _java_defaults(self):
        vars(self).setdefault("reloadTime", 0)
        vars(self).setdefault("targetingTime", 0)
        vars(self).setdefault("speed", None)
        vars(self).setdefault("MAX", 0)
        vars(self).setdefault("ZERO", 0)

    def _init_fields(self):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        if "reloadTime" not in vars(self): self.reloadTime = 0
        if "targetingTime" not in vars(self): self.targetingTime = 0
        self.speed = BasicDecimal.ZERO_BIGDECIMAL
        self.MAX = 10240
        self.ZERO = 0
    

    @java_hints(reloadTime="long", targetingTime="long", speed="long", damage="int", dissipation="int")
    def __init__(self, reloadTime, targetingTime, speed, damage, dissipation):
        WeaponProperties._java_defaults(self)
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        super(WeaponProperties, self).__init__()
        WeaponProperties._init_fields(self)
        if speed < self.MAX and speed != 0 and not (WeaponProperties.messageSent):
            MESSAGE = "Danger Danger Danger: Speed probably to slow if using 1 degree calculations as velocity for a single axis could be below 1024: "
            commonStrings = CommonStrings.getInstance()
            PreLogUtil.put(unicode(StringMaker().append(MESSAGE).appendlong(speed)), self, commonStrings.CONSTRUCTOR)
            WeaponProperties.messageSent = True
        self.setReloadTime(reloadTime)
        self.setTargetingTime(targetingTime)
        self.setDamage(damage)
        self.setDissipation(dissipation)
        self.setSpeed(BasicDecimal(speed))
        if dissipation != self.ZERO:
            unscaledDamage = self.speed.getUnscaled() * damage
            scaledDissipation = dissipation * self.speed.getScaledFactorValue()
            value = (java_ldiv(unscaledDamage, scaledDissipation))
            self.setRange(java_idiv((_jw if [_jw for _jw in (((_jw if [_jw for _jw in (value * 9,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 10))
    

    @java_hints(reloadTime="long")
    def setReloadTime(self, reloadTime):
        self.reloadTime = reloadTime
    

    def getReloadTime(self):
        return self.reloadTime
    

    @java_hints(targetingTime="long")
    def setTargetingTime(self, targetingTime):
        self.targetingTime = targetingTime
    

    def getTargetingTime(self):
        return self.targetingTime
    

    def getSpeed(self):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        return self.speed
    

    @java_hints(speed="BasicDecimal")
    def setSpeed(self, speed):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        self.speed = speed
    

    @java_hints(range="int")
    def getDamageI(self, range):
        return self.getDamage() - (java_divide((self.getDissipation() * range), self.speed.getScaled()))
    

    def toStringArray(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        index = 0
        stringArray = [None] * (3)
        stringBuffer = StringMaker()
        stringArray[([index for index in (index + 1,)][0] - 1 if index < 1073741823 else ([index for index in (index + 1,)][0] - 1 if index != 2147483647 else [index for index in (-2147483648,)][0] + 4294967295))] = unicode(stringBuffer.append(WeaponProperties.DAMAGE).appendint(int(self.getDamage())))
        stringBuffer.delete(0, stringBuffer.length())
        stringArray[([index for index in (index + 1,)][0] - 1 if index < 1073741823 else ([index for index in (index + 1,)][0] - 1 if index != 2147483647 else [index for index in (-2147483648,)][0] + 4294967295))] = unicode(stringBuffer.append(WeaponProperties.RANGE).appendint(int(self.getRange())))
        stringBuffer.delete(0, stringBuffer.length())
        stringArray[([index for index in (index + 1,)][0] - 1 if index < 1073741823 else ([index for index in (index + 1,)][0] - 1 if index != 2147483647 else [index for index in (-2147483648,)][0] + 4294967295))] = unicode(stringBuffer.append(WeaponProperties.RELOAD).appendlong(self.getReloadTime()))
        return stringArray
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        stringBuffer = StringMaker()
        stringBuffer.append(WeaponProperties.DAMAGE).appendint(int(self.getDamage()))
        stringBuffer.append(CommonSeps.getInstance().SPACE)
        stringBuffer.append(WeaponProperties.RANGE).appendint(int(self.getRange()))
        stringBuffer.append(CommonSeps.getInstance().SPACE)
        stringBuffer.append(WeaponProperties.RELOAD).appendlong(self.getReloadTime())
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.math.BasicDecimal import BasicDecimal
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings


def _WeaponProperties_NULL_WEAPON_PROPERTIES():
    return WeaponProperties(0, 0, 0, 0, ((int(0) + 32768) % 65536 - 32768))

lazy_static(WeaponProperties, "NULL_WEAPON_PROPERTIES", _WeaponProperties_NULL_WEAPON_PROPERTIES)

