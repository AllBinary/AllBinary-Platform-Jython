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
# package org.allbinary.game.ag.ai.scroller

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.game.ag.ai.scroller.BasePatrolAI import BasePatrolAI


@java_inherited_overloads
class RandomPatrolAI(BasePatrolAI):
    def _java_defaults(self):
        vars(self).setdefault("changedDirection", False)

    def _init_fields(self):
        self.changedDirection = True
    

    def __init__(self, hashtable, ownerLayerInterface, gameInput):
        RandomPatrolAI._java_defaults(self)
        from ab.org.allbinary.game.input.GameInput import GameInput
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        super(RandomPatrolAI, self).__init__(hashtable, ownerLayerInterface, gameInput)
        RandomPatrolAI._init_fields(self)
        self.updateRandomDistance()
    

    def updateRandomDistance(self):
        from ab.org.allbinary.game.rand.MyRandomFactory import MyRandomFactory
        self.currentDistance = MyRandomFactory.getInstance().getAbsoluteNextInt(int(self.maxDistance))
    

    # throws Exception
    def processAI(self, allBinaryLayerManager):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        java_super_call(super(RandomPatrolAI, self), "update")
        java_super_call(super(RandomPatrolAI, self), "processKeyAI", self.keyDirection)
        if self.changedDirection:
            java_super_call(super(RandomPatrolAI, self), "processKeyAI", Canvas.KEY_NUM1)
            self.updateRandomDistance()
            self.changedDirection = False
    

    def nextDirection(self):
        java_super_call(super(RandomPatrolAI, self), "nextDirection")
        self.changedDirection = True
# from javax.microedition.lcdui.Canvas import Canvas
# from org.allbinary.game.input.GameInput import GameInput
# from org.allbinary.game.rand.MyRandomFactory import MyRandomFactory
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.util.ABHashtable import ABHashtable


