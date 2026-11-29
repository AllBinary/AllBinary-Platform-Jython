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
# package org.allbinary.game.combat

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class CombatBaseBehavior(object):
    NULL_COMBAT_BEHAVIOR = None

    def _init_fields(self):
        if "damageableBaseBehavior" not in vars(self): self.damageableBaseBehavior = None
        if "destroyableBaseBehavior" not in vars(self): self.destroyableBaseBehavior = None
        if "readyForExplosion" not in vars(self): self.readyForExplosion = False
    

    def __init__(self, damageableBaseBehavior, destroyableBaseBehavior):
        from ab.org.allbinary.game.combat.damage.DamageableBaseBehavior import DamageableBaseBehavior
        from ab.org.allbinary.game.combat.destroy.DestroyableBaseBehavior import DestroyableBaseBehavior
        CombatBaseBehavior._init_fields(self)
        self.damageableBaseBehavior = damageableBaseBehavior
        self.destroyableBaseBehavior = destroyableBaseBehavior
    

    def getDamageableBaseBehavior(self):
        from ab.org.allbinary.game.combat.damage.DamageableBaseBehavior import DamageableBaseBehavior
        return self.damageableBaseBehavior
    

    def getDestroyableBaseBehavior(self):
        from ab.org.allbinary.game.combat.destroy.DestroyableBaseBehavior import DestroyableBaseBehavior
        return self.destroyableBaseBehavior
    

    def isReadyForExplosion(self):
        return self.readyForExplosion
    

    def setReadyForExplosion(self, readyForExplosion):
        self.readyForExplosion = readyForExplosion
# from org.allbinary.game.combat.damage.DamageableBaseBehavior import DamageableBaseBehavior
# from org.allbinary.game.combat.destroy.DestroyableBaseBehavior import DestroyableBaseBehavior


def _CombatBaseBehavior_NULL_COMBAT_BEHAVIOR():
    from ab.org.allbinary.game.combat.damage.DamageableBaseBehavior import DamageableBaseBehavior
    from ab.org.allbinary.game.combat.destroy.DestroyableBaseBehavior import DestroyableBaseBehavior
    return CombatBaseBehavior(DamageableBaseBehavior.getInstance(), DestroyableBaseBehavior.getInstance())

lazy_static(CombatBaseBehavior, "NULL_COMBAT_BEHAVIOR", _CombatBaseBehavior_NULL_COMBAT_BEHAVIOR)

