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
# package org.allbinary.game.combat.damage

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class DamageUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.COLLIDE = "collide"
    

    @staticmethod
    def getInstance():
        return DamageUtil.instance
    

    def __init__(self):
        DamageUtil._init_fields(self)
    

    # throws Exception
    def process(self, damageableInterface, damageableInterface2):
        damageableInterface.damage(damageableInterface2.getDamage(0), 0)
    

    # throws Exception
    def debugDamage(self, collidableInterfaceCompositeInterface1, collidableInterfaceCompositeInterface):
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        collidableDestroyableDamageableLayer = collidableInterfaceCompositeInterface
        damage = collidableDestroyableDamageableLayer.getDamage(0)
        if damage > 20000:
            stringBuffer = StringMaker()
            stringBuffer.append("Collision ")
            stringBuffer.append(unicode(collidableInterfaceCompositeInterface1))
            stringBuffer.append(" with: ")
            stringBuffer.append(unicode(collidableInterfaceCompositeInterface))
            stringBuffer.append(" damage: ")
            stringBuffer.appendint(damage)
            self.logUtil.putF(unicode(stringBuffer), collidableInterfaceCompositeInterface1, self.COLLIDE)
# from org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
# from org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker


def _DamageUtil_instance():
    return DamageUtil()

lazy_static(DamageUtil, "instance", _DamageUtil_instance)

