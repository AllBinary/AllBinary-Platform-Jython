# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.image.gui

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.System import System
from ab.java.lang.JavaThread import JavaThread
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.media.image.ImageProcessorInputCompositeInterface import ImageProcessorInputCompositeInterface
# from javax.swing.JPanel import JPanel


@java_inherited_overloads
class CreateIconImagesJPanel(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(JPanel, ImageProcessorInputCompositeInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("imageProcessorInput", None)
        vars(self).setdefault("aboveJButton", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "imageProcessorInput" not in vars(self): self.imageProcessorInput = None
        if "aboveJButton" not in vars(self): self.aboveJButton = None
    

    @java_hints(imageProcessorInput="ImageProcessorInput")
    def __init__(self, imageProcessorInput):
        CreateIconImagesJPanel._java_defaults(self)
        from ab.org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
        super(CreateIconImagesJPanel, self).__init__()
        CreateIconImagesJPanel._init_fields(self)
        self.initComponents()
        self.imageProcessorInput = imageProcessorInput
        numberStringArray = [None] * (101)
        numberStringArray[0] = java_str(-1)
        for index in range(1, 100):
            numberStringArray[index] = java_str(index)
        araster = self.imageProcessorInput.getBufferedImageArray()[0].getAlphaRaster()
        if araster is None:
            print("there is no Alpha channel!!!!!!!!!")
        else:
            print("Alpha channel found !")
    

    def process(self):
        from ab.java.io.File import File
        from ab.org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.media.image.ImagePersistanceUtil import ImagePersistanceUtil
        from ab.org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
        from ab.org.allbinary.media.image.ImageUtil import ImageUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        _java_listener_owner = self
        class _JavaListenerN66773(JavaThread):
            
            

            def run(self):
                from ab.java.io.File import File
                from ab.org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
                from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
                from ab.org.allbinary.logic.io.file.AbFile import AbFile
                from ab.org.allbinary.logic.string.StringMaker import StringMaker
                from ab.org.allbinary.media.image.ImagePersistanceUtil import ImagePersistanceUtil
                from ab.org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
                from ab.org.allbinary.media.image.ImageUtil import ImageUtil
                from ab.org.allbinary.util.BasicArrayList import BasicArrayList
                from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
                logUtil = LogUtil.getInstance()
                try:
                    imageUtil = ImageUtil.getInstance()
                    stringMaker = StringMaker()
                    imageProcessorInput = _java_listener_owner.getImageProcessorInput()
                    files = imageProcessorInput.getFiles()
                    iconWidthList = BasicArrayListD()
                    iconHeightList = BasicArrayListD()
                    iconWidthList.add(864)
                    iconHeightList.add(864)
                    ANDROID = "android-icon-"
                    IOS = "ios-icon-"
                    size = iconWidthList.size()
                    width = 0
                    height = 0
                    for index2 in range(0, size):
                        width = int((iconWidthList.get(index2)))
                        height = int((iconHeightList.get(index2)))
                        generatedBufferedImageArray = imageUtil.createBufferedImage3(imageProcessorInput.getBufferedImageArray(), width, height, True)
                        imagePersistanceUtil = ImagePersistanceUtil.getInstance()
                        for index in range(0, len(generatedBufferedImageArray)):
                            filePath = files[index].getAbsolutePath()
                            endIndex = filePath.rfind('\\')
                            path = java_substring(filePath, 0, (_jw if [_jw for _jw in (endIndex + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
                            stringMaker.delete(0, stringMaker.length())
                            stringMaker.append(path).append(ANDROID).appendint(width).append(CanvasStrings.getInstance()._PNG)
                            newFilePath = unicode(stringMaker)
                            imagePersistanceUtil.saveWithBatik(AbFile.createAbFile(newFilePath), generatedBufferedImageArray[index])
                            stringMaker.delete(0, stringMaker.length())
                            stringMaker.append(path).append(IOS).appendint(width).append(CanvasStrings.getInstance()._PNG)
                            newFilePath = unicode(stringMaker)
                            imagePersistanceUtil.saveWithBatik(AbFile.createAbFile(newFilePath), generatedBufferedImageArray[index])
                    _java_listener_owner.getParent().repaint()
                except Exception as e:
                    logUtil.put(_java_listener_owner.commonStrings.EXCEPTION, self, _java_listener_owner.commonStrings.RUN, e)
        _JavaListenerN66773()
            .start()
    

    def getImageProcessorInput(self):
        from ab.org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
        return self.imageProcessorInput
    

    @java_hints(imageProcessorInput="ImageProcessorInput")
    def setImageProcessorInput(self, imageProcessorInput):
        from ab.org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
        self.imageProcessorInput = imageProcessorInput
    

    def initComponents(self):
        self.aboveJButton = JButton()
        self.aboveJButton.setText("Process")
        _java_listener_owner = self
        class _JavaListenerN68899(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "aboveJButtonActionPerformed") else _java_listener_owner).aboveJButtonActionPerformed(evt)
        self.aboveJButton.addActionListener(_JavaListenerN68899()
            )
        layout = GroupLayout(self)
        self.setLayout(layout)
        layout.setHorizontalGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(layout.createSequentialGroup().addComponent(self.aboveJButton).addGap(0, 335, 32767)))
        layout.setVerticalGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(layout.createSequentialGroup().addContainerGap().addComponent(self.aboveJButton).addContainerGap(286, 32767)))
    

    @java_hints(evt="ActionEvent")
    def aboveJButtonActionPerformed(self, evt):
        self.process()
# from java.awt.image.BufferedImage import BufferedImage
# from java.awt.image.Raster import Raster
# from java.io.File import File
# from org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.media.image.ImagePersistanceUtil import ImagePersistanceUtil
# from org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
# from org.allbinary.media.image.ImageUtil import ImageUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from java.awt.event.ActionEvent import ActionEvent
# from java.awt.event.ActionListener import ActionListener
# from javax.swing.GroupLayout import GroupLayout
# from javax.swing.JButton import JButton


