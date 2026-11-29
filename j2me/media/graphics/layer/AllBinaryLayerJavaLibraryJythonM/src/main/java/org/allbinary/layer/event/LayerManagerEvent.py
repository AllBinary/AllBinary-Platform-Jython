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
# package org.allbinary.layer.event

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


@java_inherited_overloads
class LayerManagerEvent(AllBinaryEventObject):
    def _java_defaults(self):
        vars(self).setdefault("layerInterface", None)
        vars(self).setdefault("crud", None)

    def _init_fields(self):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        self.layerInterface = AllBinaryLayer.NULL_ALLBINARY_LAYER
        if "crud" not in vars(self): self.crud = None
    

    def __init__(self, layerManager, crud):
        LayerManagerEvent._java_defaults(self)
        from ab.org.allbinary.layer.LayerManager import LayerManager
        super(LayerManagerEvent, self).__init__(layerManager)
        LayerManagerEvent._init_fields(self)
        self.crud = crud
    

    def getLayerInterface(self):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        return self.layerInterface
    

    def setLayerInterface(self, layerInterface):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        self.layerInterface = layerInterface
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append("LayerManagerEvent: \n")
        stringBuffer.append("LayerInterface: ")
        stringBuffer.append(unicode(self.getLayerInterface()))
        stringBuffer.append("\nCRUD: ")
        stringBuffer.append(self.crud)
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.LayerManager import LayerManager
# from org.allbinary.logic.string.StringMaker import StringMaker


