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

from ab.org.allbinary.layer.event.LayerManagerEventListenerInterface import LayerManagerEventListenerInterface


class LayerManagerEventListener(LayerManagerEventListenerInterface):
    

    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        pass
    

    # throws Exception
    def onCreateLayerManagerEvent(self, layerManagerEvent):
        pass
    

    # throws Exception
    def onDeleteLayerManagerEvent(self, layerManagerEvent):
        pass
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


