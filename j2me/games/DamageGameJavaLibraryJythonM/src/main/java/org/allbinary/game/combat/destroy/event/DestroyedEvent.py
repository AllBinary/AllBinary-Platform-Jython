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
# package org.allbinary.game.combat.destroy.event

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


@java_inherited_overloads
class DestroyedEvent(AllBinaryEventObject):
    def _java_defaults(self):
        vars(self).setdefault("allBinaryGameCanvas", None)
        vars(self).setdefault("allBinaryLayerInterface", None)

    def _init_fields(self):
        from ab.org.allbinary.game.displayable.canvas.NullGameCanvas import NullGameCanvas
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        self.allBinaryGameCanvas = NullGameCanvas.getInstance()
        self.allBinaryLayerInterface = AllBinaryLayer.NULL_ALLBINARY_LAYER
    

    def __init__(self, combatGameCanvas):
        DestroyedEvent._java_defaults(self)
        from ab.org.allbinary.game.combat.destroy.event.DestroyedEventHandler import DestroyedEventHandler
        from ab.org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
        super(DestroyedEvent, self).__init__(DestroyedEventHandler.getInstance())
        DestroyedEvent._init_fields(self)
        self.setAllBinaryGameCanvas(combatGameCanvas)
    

    def getAllBinaryGameCanvas(self):
        from ab.org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
        return self.allBinaryGameCanvas
    

    def getLayerInterface(self):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        return self.allBinaryLayerInterface
    

    def setAllBinaryGameCanvas(self, allBinaryGameCanvas):
        from ab.org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
        self.allBinaryGameCanvas = allBinaryGameCanvas
    

    def setLayerInterfaceForCircularStaticPool(self, allBinaryLayerInterface):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        self.allBinaryLayerInterface = allBinaryLayerInterface
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        stringBuffer = StringMaker()
        stringBuffer.append("DestroyedEvent: \n")
        stringBuffer.append("AllBinaryLayerInterface: ")
        stringBuffer.append(unicode(self.allBinaryLayerInterface))
        stringBuffer.append("\nAllBinaryGameCanvas: ")
        stringBuffer.append(StringUtil.getInstance().toString(self.getAllBinaryGameCanvas()))
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
# from org.allbinary.game.displayable.canvas.NullGameCanvas import NullGameCanvas
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil


