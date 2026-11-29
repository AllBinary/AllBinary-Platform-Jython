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
# package org.allbinary.game.combat.destroy

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.combat.destroy.DestroyableInterface import DestroyableInterface


class DestroyableBaseBehavior(DestroyableInterface):
    instance = None
    

    @staticmethod
    def getInstance():
        return DestroyableBaseBehavior.instance
    

    def getName(self):
        return __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(self))
    

    # throws Exception
    def isDestroyed(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        raise Exception(CommonStrings.getInstance().NOT_IMPLEMENTED)
    

    def setDestroyed(self, destroyed):
        pass
# from org.allbinary.string.CommonStrings import CommonStrings


def _DestroyableBaseBehavior_instance():
    return DestroyableBaseBehavior()

lazy_static(DestroyableBaseBehavior, "instance", _DestroyableBaseBehavior_instance)

