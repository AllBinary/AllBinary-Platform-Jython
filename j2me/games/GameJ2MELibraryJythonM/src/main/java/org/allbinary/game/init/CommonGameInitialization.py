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
# package org.allbinary.game.init

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.init.BaseGameInitialization import BaseGameInitialization


@java_inherited_overloads
class CommonGameInitialization(BaseGameInitialization):
    def _java_defaults(self):
        vars(self).setdefault("commonStrings", None)

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.commonStrings = CommonStrings.getInstance()
    

    @java_hints(resourceInitializationArray="list[ResourceInitialization]", portion="int")
    def __init__(self, resourceInitializationArray, portion):
        CommonGameInitialization._java_defaults(self)
        from ab.org.allbinary.game.resource.ResourceInitialization import ResourceInitialization
        super(CommonGameInitialization, self).__init__(resourceInitializationArray, portion)
        CommonGameInitialization._init_fields(self)
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface", commandListener="CommandListener", level="int")
    def init(self, abeClientInformation, commandListener, level):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.game.resource.ResourceLoadingLevelFactory import ResourceLoadingLevelFactory
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        java_super_call(super(CommonGameInitialization, self), "init", abeClientInformation, commandListener, level)
        resourceLoadingLevelFactory = ResourceLoadingLevelFactory.getInstance()
        if not (java_predicate(self, "isGameInitialized")) and level == resourceLoadingLevelFactory.LOAD_ALL.getLevel():
            self.setGameInitialized(True)
            progressCanvas = ProgressCanvasFactory.getInstance()
            SmallIntegerSingletonFactory.getInstance().init()
            progressCanvas.addNormalPortion(50, "Integers")
            PointFactory.getInstance().init()
            progressCanvas.addNormalPortion(50, "Points")
            AngleFactory.getInstance()
            progressCanvas.addNormalPortion(50, "Angles")
            self.initGame()
            self.resourceInitializationArray[self.GAME_RESOURCES].init()
        java_super_call(super(CommonGameInitialization, self), "resourceInitialization", level)
    

    # throws Exception
    def initGame(self):
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
# from javax.microedition.lcdui.CommandListener import CommandListener
# from org.allbinary.game.resource.ResourceInitialization import ResourceInitialization
# from org.allbinary.game.resource.ResourceLoadingLevelFactory import ResourceLoadingLevelFactory
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.math.AngleFactory import AngleFactory
# from org.allbinary.string.CommonStrings import CommonStrings


