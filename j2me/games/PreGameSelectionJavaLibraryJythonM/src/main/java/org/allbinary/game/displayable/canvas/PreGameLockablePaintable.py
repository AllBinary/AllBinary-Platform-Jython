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
# package org.allbinary.game.displayable.canvas

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.graphics.form.LockablePaintable import LockablePaintable


@java_inherited_overloads
class PreGameLockablePaintable(LockablePaintable):
    def _java_defaults(self):
        vars(self).setdefault("halfWidth", 0)
        vars(self).setdefault("paintableForm", None)

    def _init_fields(self):
        if "halfWidth" not in vars(self): self.halfWidth = 0
        if "paintableForm" not in vars(self): self.paintableForm = None
    

    @java_hints(paintableForm="ScrollCurrentSelectionForm", lockedIndex="int")
    def __init__(self, paintableForm, lockedIndex):
        PreGameLockablePaintable._java_defaults(self)
        from ab.org.allbinary.image.GameFeatureImageCacheFactory import GameFeatureImageCacheFactory
        from ab.org.allbinary.logic.system.security.licensing.LockedResources import LockedResources
        from ab.org.allbinary.graphics.form.ScrollCurrentSelectionForm import ScrollCurrentSelectionForm
        super(PreGameLockablePaintable, self).__init__(lockedIndex)
        PreGameLockablePaintable._init_fields(self)
        self.paintableForm = paintableForm
        self.halfWidth = java_divide(GameFeatureImageCacheFactory.getInstance().getWithKey(LockedResources.getInstance().LOCKED_DEMO_GAME_FEATURE_RESOURCE).getWidth(), 2)
    

    @java_hints(graphics="Graphics", currentIndex="int", x="int", y="int")
    def paint(self, graphics, currentIndex, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.logic.system.security.licensing.LockedUtil import LockedUtil
        if java_predicate(LockedUtil.getInstance(), "isLocked") and self.getPaintableForm().getSelectedIndex() >= self.getLockedIndex():
            self.getAnimation().paintXY(graphics, self.getPaintableForm().getDx() - self.halfWidth, self.getPaintableForm().getDy() + 34)
    

    def getPaintableForm(self):
        from ab.org.allbinary.graphics.form.ScrollCurrentSelectionForm import ScrollCurrentSelectionForm
        return self.paintableForm
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.image.GameFeatureImageCacheFactory import GameFeatureImageCacheFactory
# from org.allbinary.logic.system.security.licensing.LockedResources import LockedResources
# from org.allbinary.logic.system.security.licensing.LockedUtil import LockedUtil
# from org.allbinary.graphics.form.ScrollCurrentSelectionForm import ScrollCurrentSelectionForm


