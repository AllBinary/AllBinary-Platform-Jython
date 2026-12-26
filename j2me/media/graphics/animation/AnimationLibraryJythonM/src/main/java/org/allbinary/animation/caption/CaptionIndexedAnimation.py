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
# package org.allbinary.animation.caption

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation


@java_inherited_overloads
class CaptionIndexedAnimation(IndexedAnimation):
    def _java_defaults(self):
        vars(self).setdefault("animationInterface", None)
        vars(self).setdefault("movieIndexedAnimationInterface", None)
        vars(self).setdefault("captionDx", 0)
        vars(self).setdefault("captionDy", 0)
        vars(self).setdefault("dx", 0)
        vars(self).setdefault("dy", 0)
        vars(self).setdefault("time", 0)
        vars(self).setdefault("END_EVENT", None)
        vars(self).setdefault("timeDelayHelper", None)
        vars(self).setdefault("player", None)

    def _init_fields(self):
        if "animationInterface" not in vars(self): self.animationInterface = None
        if "movieIndexedAnimationInterface" not in vars(self): self.movieIndexedAnimationInterface = None
        if "captionDx" not in vars(self): self.captionDx = 0
        if "captionDy" not in vars(self): self.captionDy = 0
        if "dx" not in vars(self): self.dx = 0
        if "dy" not in vars(self): self.dy = 0
        if "time" not in vars(self): self.time = 0
        if "END_EVENT" not in vars(self): self.END_EVENT = None
        if "timeDelayHelper" not in vars(self): self.timeDelayHelper = None
        if "player" not in vars(self): self.player = None
    

    @java_hints(animationInterface="Animation", movieIndexedAnimationInterface="IndexedAnimation", player="Player", captionDx="int", captionDy="int", dx="int", dy="int", time="int", animationBehavior="AnimationBehavior")
    def __init__(self, animationInterface, movieIndexedAnimationInterface, player, captionDx, captionDy, dx, dy, time, animationBehavior):
        CaptionIndexedAnimation._java_defaults(self)
        from ab.javax.microedition.media.Player import Player
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        super(CaptionIndexedAnimation, self).__init__(animationBehavior)
        CaptionIndexedAnimation._init_fields(self)
        self.animationInterface = animationInterface
        self.movieIndexedAnimationInterface = movieIndexedAnimationInterface
        self.captionDx = captionDx
        self.captionDy = captionDy
        self.dx = dx
        self.dy = dy
        self.time = time
        self.END_EVENT = AllBinaryEventObject(self)
        timePerFrame = java_idiv(self.time, self.getSize())
        self.timeDelayHelper = TimeDelayHelper(timePerFrame)
        self.player = player
        self.player.start()
    

    # throws Exception
    def nextFrame(self):
        from ab.org.allbinary.animation.AnimationEventHandler import AnimationEventHandler
        from ab.org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
        if self.timeDelayHelper.isTime(GameTickTimeDelayHelperFactory.getInstance().startTime):
            self.movieIndexedAnimationInterface.nextFrame()
        if java_predicate(self, "isLastFrame"):
            AnimationEventHandler.getInstance().fireEvent(self.END_EVENT)
    

    def isLastFrame(self):
        if self.movieIndexedAnimationInterface.getFrame() == (_jw if [_jw for _jw in (self.getSize() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
            return True
        else:
            return False
    

    def previousFrame(self):
        self.movieIndexedAnimationInterface.previousFrame()
    

    @java_hints(index="int")
    def setFrame(self, index):
        self.movieIndexedAnimationInterface.setFrame(index)
    

    def getFrame(self):
        return self.movieIndexedAnimationInterface.getFrame()
    

    def getSize(self):
        return self.movieIndexedAnimationInterface.getSize()
    

    @java_hints(sequence="list[int]")
    def setSequence(self, sequence):
        pass
    

    def getSequence(self):
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        return PrimitiveIntUtil.getArrayInstance()
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.animationInterface.paintXY(graphics, (_jw if [_jw for _jw in (x + self.captionDx,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (y + self.captionDy,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        self.movieIndexedAnimationInterface.paintXY(graphics, (_jw if [_jw for _jw in (x + self.captionDx + self.dx,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (y + self.captionDy + self.dy,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
    

    @java_hints(graphics="Graphics", x="int", y="int", z="int")
    def paintThreedXYZ(self, graphics, x, y, z):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.animationInterface.paintThreedXYZ(graphics, (_jw if [_jw for _jw in (x + self.captionDx,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (y + self.captionDy,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), z)
        self.movieIndexedAnimationInterface.paintThreedXYZ(graphics, (_jw if [_jw for _jw in (x + self.captionDx + self.dx,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (y + self.captionDy + self.dy,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), z)
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.media.Player import Player
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.animation.AnimationEventHandler import AnimationEventHandler
# from org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper


