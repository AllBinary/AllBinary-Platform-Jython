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
# package org.allbinary.logic.visual.transform.info

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


class TransformInfoInterfaceView(DomNodeInterface):

    def _init_fields(self):
        if "transformInfoInterface" not in vars(self): self.transformInfoInterface = None
    

    def __init__(self, transformInfoInterface):
        TransformInfoInterfaceView._init_fields(self)
        self.transformInfoInterface = transformInfoInterface
    

    # throws Exception
    def toXmlNode(self, document):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return ModDomHelper.createNameValueNodes(document, TransformInfoData.getInstance().NAME, self.transformInfoInterface.toHashMap())
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


