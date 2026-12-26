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
# package org.allbinary.game.layer.special

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.combat.damage.DamageableInterface import DamageableInterface
from ab.org.allbinary.game.combat.destroy.DestroyableInterface import DestroyableInterface
from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
from ab.org.allbinary.game.layer.pickup.PickupCompositeInterface import PickupCompositeInterface
from ab.org.allbinary.game.layer.special.SpecialGameInputInterface import SpecialGameInputInterface


@java_inherited_overloads
class CollidableDestroyableDamageableLayer(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(CollidableCompositeLayer, DestroyableInterface, DamageableInterface, PickupCompositeInterface, SpecialGameInputInterface))
    NULL_COLLIDABLE_DESTROYABLE_DAMAGE_LAYER = None
    READYFOREXPLOSION = "ReadyForExplosion: "
    def _java_defaults(self):
        vars(self).setdefault("groupInterface", None)
        vars(self).setdefault("readyForExplosion", False)
        vars(self).setdefault("initWidth", 0)
        vars(self).setdefault("initHeight", 0)
        vars(self).setdefault("initX", 0)
        vars(self).setdefault("initY", 0)
        vars(self).setdefault("initZ", 0)
        vars(self).setdefault("partInterfaceArrayP", None)
        vars(self).setdefault("pickupBehavior", None)
        vars(self).setdefault("allBinaryGameLayerManagerP", None)
        vars(self).setdefault("isDraggable", False)
        vars(self).setdefault("isDragged", False)
        vars(self).setdefault("isDropped", False)

    def _init_fields(self):
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.game.part.PartInterfaceUtil import PartInterfaceUtil
        if "groupInterface" not in vars(self): self.groupInterface = None
        if "readyForExplosion" not in vars(self): self.readyForExplosion = False
        if "initWidth" not in vars(self): self.initWidth = 0
        if "initHeight" not in vars(self): self.initHeight = 0
        if "initX" not in vars(self): self.initX = 0
        if "initY" not in vars(self): self.initY = 0
        if "initZ" not in vars(self): self.initZ = 0
        self.partInterfaceArrayP = PartInterfaceUtil.getZeroArray()
        if "pickupBehavior" not in vars(self): self.pickupBehavior = None
        self.allBinaryGameLayerManagerP = AllBinaryGameLayerManager.getNullInstance()
        self.isDraggable = False
        self.isDragged = False
        self.isDropped = False
    

    @staticmethod
    def getNullInstance():
        from ab.org.allbinary.game.identification.BasicGroupFactory import BasicGroupFactory
        from ab.org.allbinary.graphics.RectangleFactory import RectangleFactory
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        if CollidableDestroyableDamageableLayer.NULL_COLLIDABLE_DESTROYABLE_DAMAGE_LAYER is NullUtil.getInstance().NULL_OBJECT:
            CollidableDestroyableDamageableLayer.NULL_COLLIDABLE_DESTROYABLE_DAMAGE_LAYER = CollidableDestroyableDamageableLayer(BasicGroupFactory.getInstance().NONE_ARRAY, StringUtil.getInstance().EMPTY_STRING, RectangleFactory.SINGLETON, ViewPositionBase.NULL_VIEW_POSITION)
        return CollidableDestroyableDamageableLayer.NULL_COLLIDABLE_DESTROYABLE_DAMAGE_LAYER
    

    @java_hints(groupInterface="list[Group]", name="str", layerInfo="Rectangle", viewPosition="ViewPositionBase")
    def __init__(self, groupInterface, name, layerInfo, viewPosition):
        CollidableDestroyableDamageableLayer._java_defaults(self)
        from ab.org.allbinary.game.collision.CollidableNeverCollideBehaviorFactory import CollidableNeverCollideBehaviorFactory
        from ab.org.allbinary.game.identification.Group import Group
        from ab.org.allbinary.game.layer.pickup.PickupBehavior import PickupBehavior
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        super(CollidableDestroyableDamageableLayer, self).__init__(name, layerInfo, viewPosition, CollidableNeverCollideBehaviorFactory.getInstance())
        CollidableDestroyableDamageableLayer._init_fields(self)
        self.initWidth = layerInfo.getWidth()
        self.initHeight = layerInfo.getHeight()
        self.groupInterface = groupInterface
        self.pickupBehavior = PickupBehavior.getNullInstance()
    

    # throws Exception
    def initPosition(self):
        self.setPosition(self.initX, self.initY, self.initZ)
    

    # throws Exception
    @java_hints(x="int", y="int", z="int")
    def initPositionXYZ(self, x, y, z):
        self.initX = x
        self.initY = y
        self.initZ = z
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        java_super_call(super(CollidableDestroyableDamageableLayer, self), "paint", graphics)
    

    # throws Exception
    @java_hints(damage="int", damageType="int")
    def damage(self, damage, damageType):
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    # throws Exception
    @java_hints(damageType="int")
    def getDamage(self, damageType):
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    # throws Exception
    def isDestroyed(self):
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    def getGroupInterface(self):
        from ab.org.allbinary.game.identification.Group import Group
        return self.groupInterface
    

    @java_hints(teamInterface="list[Group]")
    def setGroupInterface(self, teamInterface):
        from ab.org.allbinary.game.identification.Group import Group
        self.groupInterface = teamInterface
    

    # throws Exception
    @java_hints(allBinaryGameLayerManager="AllBinaryGameLayerManager")
    def setAllBinaryGameLayerManager(self, allBinaryGameLayerManager):
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        self.allBinaryGameLayerManagerP = allBinaryGameLayerManager
        if self.allBinaryGameLayerManagerP is None:
            raise RuntimeError()
    

    def isReadyForExplosion(self):
        return self.readyForExplosion
    

    @java_hints(isReadyForExplosion="bool")
    def setReadyForExplosion(self, isReadyForExplosion):
        self.readyForExplosion = isReadyForExplosion
    

    def getInitWidth(self):
        return self.initWidth
    

    def getInitHeight(self):
        return self.initHeight
    

    def getInitX(self):
        return self.initX
    

    def getInitY(self):
        return self.initY
    

    # throws Exception
    def up(self):
        pass
    

    # throws Exception
    def down(self):
        pass
    

    # throws Exception
    def right(self):
        pass
    

    # throws Exception
    def left(self):
        pass
    

    # throws Exception
    def strafeLeft(self):
        pass
    

    # throws Exception
    def strafeRight(self):
        pass
    

    # throws Exception
    @java_hints(layerManager="AllBinaryLayerManager", gameKeyEvent="GameKeyEvent")
    def fire(self, layerManager, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        pass
    

    # throws Exception
    @java_hints(layerManager="AllBinaryLayerManager", gameKeyEvent="GameKeyEvent")
    def special1(self, layerManager, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        pass
    

    # throws Exception
    @java_hints(layerManager="AllBinaryLayerManager", gameKeyEvent="GameKeyEvent")
    def special2(self, layerManager, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        pass
    

    # throws Exception
    @java_hints(layerManager="AllBinaryLayerManager", gameKeyEvent="GameKeyEvent")
    def special3(self, layerManager, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        pass
    

    # throws Exception
    @java_hints(layerManager="AllBinaryLayerManager", gameKeyEvent="GameKeyEvent")
    def special4(self, layerManager, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        pass
    

    # throws Exception
    @java_hints(layerManager="AllBinaryLayerManager", gameKeyEvent="GameKeyEvent")
    def special5(self, layerManager, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        pass
    

    # throws Exception
    @java_hints(yAnalogValue="int")
    def upAnalog(self, yAnalogValue):
        pass
    

    # throws Exception
    @java_hints(yAnalogValue="int")
    def downAnalog(self, yAnalogValue):
        pass
    

    # throws Exception
    @java_hints(xAnalogValue="int")
    def rightAnalog(self, xAnalogValue):
        pass
    

    # throws Exception
    @java_hints(xAnalogValue="int")
    def leftAnalog(self, xAnalogValue):
        pass
    

    # throws Exception
    @java_hints(layerManager="AllBinaryLayerManager", gameKeyEvent="GameKeyEvent", xAnalogValue="int")
    def rightTrigger(self, layerManager, gameKeyEvent, xAnalogValue):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        pass
    

    # throws Exception
    @java_hints(layerManager="AllBinaryLayerManager", gameKeyEvent="GameKeyEvent", xAnalogValue="int")
    def leftTrigger(self, layerManager, gameKeyEvent, xAnalogValue):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        pass
    

    @java_hints(destroyedEvent="DestroyedEvent")
    def onDestroyed(self, destroyedEvent):
        from ab.org.allbinary.game.combat.destroy.event.DestroyedEvent import DestroyedEvent
        pass
    

    def getPickupBehavior(self):
        from ab.org.allbinary.game.layer.pickup.PickupBehavior import PickupBehavior
        return self.pickupBehavior
    

    @java_hints(pickupBehavior="PickupBehavior")
    def setPickupBehavior(self, pickupBehavior):
        from ab.org.allbinary.game.layer.pickup.PickupBehavior import PickupBehavior
        self.pickupBehavior = pickupBehavior
    

    # throws Exception
    @java_hints(pickedUpLayerInterfaceFactoryInterface="PickedUpLayerInterfaceFactoryInterface")
    def addPart(self, pickedUpLayerInterfaceFactoryInterface):
        from ab.org.allbinary.game.layer.pickup.PickedUpLayerInterfaceFactoryInterface import PickedUpLayerInterfaceFactoryInterface
        pass
    

    @java_hints(partInterfaceArray="list[PartInterface]")
    def setPartInterfaceArray(self, partInterfaceArray):
        from ab.org.allbinary.game.part.PartInterface import PartInterface
        self.partInterfaceArrayP = partInterfaceArray
    

    def getPartInterfaceArray(self):
        from ab.org.allbinary.game.part.PartInterface import PartInterface
        return self.partInterfaceArrayP
    

    @java_hints(stringBuffer="StringMaker")
    def toStringAppend(self, stringBuffer):
        from ab.org.allbinary.game.identification.Group import Group
        from ab.org.allbinary.game.layer.pickup.PickupBehavior import PickupBehavior
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.math.PositionStrings import PositionStrings
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        commonSeps = CommonSeps.getInstance()
        positionStrings = PositionStrings.getInstance()
        java_super_call(super(CollidableDestroyableDamageableLayer, self), "toStringAppend", stringBuffer)
        stringBuffer.append(commonSeps.NEW_LINE)
        groupInterfaceArray = self.getGroupInterface()
        size = len(groupInterfaceArray)
        for index in range(0, size):
            stringBuffer.append(unicode(groupInterfaceArray[index]))
            stringBuffer.append(commonSeps.COMMA)
        pickupBehavior = self.getPickupBehavior()
        if pickupBehavior is not None:
            stringBuffer.append(commonSeps.NEW_LINE)
            stringBuffer.append(unicode(pickupBehavior))
        stringBuffer.append(commonSeps.NEW_LINE)
        stringBuffer.append(CollidableDestroyableDamageableLayer.READYFOREXPLOSION)
        stringBuffer.appendboolean(self.readyForExplosion)
        stringBuffer.append(commonSeps.NEW_LINE)
        stringBuffer.append(self.commonStrings.INIT)
        stringBuffer.append(commonSeps.SPACE)
        stringBuffer.append(positionStrings.X_LABEL)
        stringBuffer.appendint(self.initX)
        stringBuffer.append(positionStrings.Y_LABEL)
        stringBuffer.appendint(self.initX)
        stringBuffer.append(positionStrings.Z_LABEL)
        stringBuffer.appendint(self.initZ)
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        self.toStringAppend(stringBuffer)
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.game.collision.CollidableNeverCollideBehaviorFactory import CollidableNeverCollideBehaviorFactory
# from org.allbinary.game.combat.destroy.event.DestroyedEvent import DestroyedEvent
# from org.allbinary.game.identification.BasicGroupFactory import BasicGroupFactory
# from org.allbinary.game.identification.Group import Group
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.game.layer.pickup.PickedUpLayerInterfaceFactoryInterface import PickedUpLayerInterfaceFactoryInterface
# from org.allbinary.game.layer.pickup.PickupBehavior import PickupBehavior
# from org.allbinary.game.part.PartInterface import PartInterface
# from org.allbinary.game.part.PartInterfaceUtil import PartInterfaceUtil
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.graphics.RectangleFactory import RectangleFactory
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.math.PositionStrings import PositionStrings
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.view.ViewPositionBase import ViewPositionBase


def _CollidableDestroyableDamageableLayer_NULL_COLLIDABLE_DESTROYABLE_DAMAGE_LAYER():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(CollidableDestroyableDamageableLayer, "NULL_COLLIDABLE_DESTROYABLE_DAMAGE_LAYER", _CollidableDestroyableDamageableLayer_NULL_COLLIDABLE_DESTROYABLE_DAMAGE_LAYER)

