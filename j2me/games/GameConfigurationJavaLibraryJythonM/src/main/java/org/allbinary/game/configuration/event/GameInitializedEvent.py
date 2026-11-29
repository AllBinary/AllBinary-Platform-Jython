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
# package org.allbinary.game.configuration.event

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


@java_inherited_overloads
class GameInitializedEvent(AllBinaryEventObject):
    def _java_defaults(self):
        vars(self).setdefault("resourceLoadingLevel", None)
        vars(self).setdefault("level", 0)

    def _init_fields(self):
        from ab.org.allbinary.game.resource.ResourceLoadingLevelFactory import ResourceLoadingLevelFactory
        self.resourceLoadingLevel = ResourceLoadingLevelFactory.getInstance().LEVEL
        if "level" not in vars(self): self.level = 0
    

    def __init__(self, anyType):
        GameInitializedEvent._java_defaults(self)
        super(GameInitializedEvent, self).__init__(anyType)
        GameInitializedEvent._init_fields(self)
    

    def setLevel(self, level):
        from ab.org.allbinary.game.resource.ResourceLoadingLevelFactory import ResourceLoadingLevelFactory
        self.level = level
        self.resourceLoadingLevel = ResourceLoadingLevelFactory.getInstance().LEVEL
    

    def getLevel(self):
        return self.level
    

    def setResourceLoadingLevel(self, resourceLoadingLevel):
        from ab.org.allbinary.game.resource.ResourceLoadingLevel import ResourceLoadingLevel
        self.resourceLoadingLevel = resourceLoadingLevel
        self.level = self.resourceLoadingLevel.getLevel()
    

    def getResourceLoadingLevel(self):
        from ab.org.allbinary.game.resource.ResourceLoadingLevel import ResourceLoadingLevel
        return self.resourceLoadingLevel
# from org.allbinary.game.resource.ResourceLoadingLevel import ResourceLoadingLevel
# from org.allbinary.game.resource.ResourceLoadingLevelFactory import ResourceLoadingLevelFactory


