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
# package org.allbinary.graphics.form

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.graphics.form.ItemPaintable import ItemPaintable


@java_inherited_overloads
class LockablePaintable(ItemPaintable):
    def _java_defaults(self):
        vars(self).setdefault("animation", None)
        vars(self).setdefault("lockedIndex", 0)

    def _init_fields(self):
        from ab.org.allbinary.animation.FeaturedAnimationInterfaceFactoryInterfaceFactory import FeaturedAnimationInterfaceFactoryInterfaceFactory
        from ab.org.allbinary.logic.system.security.licensing.LockedResources import LockedResources
        self.animation = FeaturedAnimationInterfaceFactoryInterfaceFactory.getInstance().get(LockedResources.getInstance().LOCKED_DEMO_GAME_FEATURE_RESOURCE).getInstance(0)
        if "lockedIndex" not in vars(self): self.lockedIndex = 0
    

    @java_hints(lockedIndex="int")
    def __init__(self, lockedIndex):
        LockablePaintable._java_defaults(self)
        super(LockablePaintable, self).__init__()
        LockablePaintable._init_fields(self)
        self.lockedIndex = lockedIndex
    

    @java_hints(graphics="Graphics", currentIndex="int", x="int", y="int")
    def paint(self, graphics, currentIndex, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.logic.system.security.licensing.LockedUtil import LockedUtil
        if java_predicate(LockedUtil.getInstance(), "isLocked") and currentIndex >= self.getLockedIndex():
            self.getAnimation().paintXY(graphics, x, y)
    

    def getLockedIndex(self):
        return self.lockedIndex
    

    def getAnimation(self):
        from ab.org.allbinary.animation.Animation import Animation
        return self.animation
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.FeaturedAnimationInterfaceFactoryInterfaceFactory import FeaturedAnimationInterfaceFactoryInterfaceFactory
# from org.allbinary.logic.system.security.licensing.LockedResources import LockedResources
# from org.allbinary.logic.system.security.licensing.LockedUtil import LockedUtil


