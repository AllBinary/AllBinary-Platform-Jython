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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.collision.CollidableInterfaceCompositeInterface import CollidableInterfaceCompositeInterface
from ab.org.allbinary.game.layer.AllBinaryGameLayer import AllBinaryGameLayer


@java_inherited_overloads
class CollidableCompositeLayer(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AllBinaryGameLayer, CollidableInterfaceCompositeInterface))
    NULL_COLLIDABLE_COMPOSITE_LAYER = None
    def _java_defaults(self):
        vars(self).setdefault("collidableInferface", None)

    def _init_fields(self):
        from ab.org.allbinary.game.collision.CollidableNeverCollideBehaviorFactory import CollidableNeverCollideBehaviorFactory
        self.collidableInferface = CollidableNeverCollideBehaviorFactory.getInstance().createBehavior()
    

    @staticmethod
    def getNullInstance():
        from ab.org.allbinary.game.collision.CollidableNeverCollideBehaviorFactory import CollidableNeverCollideBehaviorFactory
        from ab.org.allbinary.graphics.RectangleFactory import RectangleFactory
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if CollidableCompositeLayer.NULL_COLLIDABLE_COMPOSITE_LAYER is NullUtil.getInstance().NULL_OBJECT:
            CollidableCompositeLayer.NULL_COLLIDABLE_COMPOSITE_LAYER = CollidableCompositeLayer(StringUtil.getInstance().EMPTY_STRING, RectangleFactory.SINGLETON, ViewPositionBase.NULL_VIEW_POSITION, CollidableNeverCollideBehaviorFactory.getInstance())
        return CollidableCompositeLayer.NULL_COLLIDABLE_COMPOSITE_LAYER
    

    @java_hints(name="str", layerInfo="Rectangle", viewPosition="ViewPositionBase", collidableBaseBehaviorFactory="CollidableBaseBehaviorFactory")
    def __init__(self, name, layerInfo, viewPosition, collidableBaseBehaviorFactory):
        CollidableCompositeLayer._java_defaults(self)
        from ab.org.allbinary.game.collision.CollidableBaseBehaviorFactory import CollidableBaseBehaviorFactory
        from ab.org.allbinary.game.collision.CollidableNeverCollideBehaviorFactory import CollidableNeverCollideBehaviorFactory
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        super(CollidableCompositeLayer, self).__init__(name, layerInfo, viewPosition)
        CollidableCompositeLayer._init_fields(self)
        if collidableBaseBehaviorFactory is not CollidableNeverCollideBehaviorFactory.getInstance():
            self.setCollidableInferface(collidableBaseBehaviorFactory.createBehavior())
    

    def getArtificialIntelligenceInterface(self):
        from ab.org.allbinary.ai.ArtificialIntelligence import ArtificialIntelligence
        from ab.org.allbinary.ai.ArtificialIntelligenceInterface import ArtificialIntelligenceInterface
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        ForcedLogUtil.log(self.commonStrings.NOT_IMPLEMENTED, self)
        return ArtificialIntelligence.getInstance()
    

    def getCollidableInferface(self):
        from ab.org.allbinary.game.collision.CollidableBaseBehavior import CollidableBaseBehavior
        return self.collidableInferface
    

    @java_hints(collidableInferface="CollidableBaseBehavior")
    def setCollidableInferface(self, collidableInferface):
        from ab.org.allbinary.game.collision.CollidableBaseBehavior import CollidableBaseBehavior
        self.collidableInferface = collidableInferface
    

    def implmentsCollidableInterface(self):
        return True
    

    @java_hints(stringBuffer="StringMaker")
    def toStringAppend(self, stringBuffer):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        commonSeps = CommonSeps.getInstance()
        java_super_call(super(CollidableCompositeLayer, self), "toStringAppend", stringBuffer)
        stringBuffer.append(commonSeps.NEW_LINE)
        stringBuffer.append(unicode(self.getCollidableInferface()))
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        self.toStringAppend(stringBuffer)
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.ai.ArtificialIntelligence import ArtificialIntelligence
# from org.allbinary.ai.ArtificialIntelligenceInterface import ArtificialIntelligenceInterface
# from org.allbinary.game.collision.CollidableBaseBehavior import CollidableBaseBehavior
# from org.allbinary.game.collision.CollidableBaseBehaviorFactory import CollidableBaseBehaviorFactory
# from org.allbinary.game.collision.CollidableNeverCollideBehaviorFactory import CollidableNeverCollideBehaviorFactory
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.graphics.RectangleFactory import RectangleFactory
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.view.ViewPositionBase import ViewPositionBase
# from org.allbinary.logic.NullUtil import NullUtil


def _CollidableCompositeLayer_NULL_COLLIDABLE_COMPOSITE_LAYER():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(CollidableCompositeLayer, "NULL_COLLIDABLE_COMPOSITE_LAYER", _CollidableCompositeLayer_NULL_COLLIDABLE_COMPOSITE_LAYER)

