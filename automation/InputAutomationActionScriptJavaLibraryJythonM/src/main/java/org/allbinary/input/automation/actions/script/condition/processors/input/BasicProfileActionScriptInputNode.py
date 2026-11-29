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
# package org.allbinary.input.automation.actions.script.condition.processors.input

from __future__ import absolute_import, division, print_function, unicode_literals



class BasicProfileActionScriptInputNode(object):

    def __init__(self, *args):
        if len(args) == 1:
            BasicProfileActionScriptInputNode._constructor1(self, *args)
        elif len(args) == 0:
            BasicProfileActionScriptInputNode._constructor0(self, *args)
    

    def _constructor1(self, node):
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.GenericProfileActionScriptInputData import GenericProfileActionScriptInputData
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.w3c.dom.Node import Node
        actionNode = DomSearchHelper.getNode(GenericProfileActionScriptInputData.NAME, node.getChildNodes())
    

    def _constructor0(self):
        pass
    

    # throws Exception
    def toXmlNode(self, document):
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.GenericProfileActionScriptInputData import GenericProfileActionScriptInputData
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = document.createElement(GenericProfileActionScriptInputData.NAME)
        return node
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


