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
# package org.allbinary.image.gui

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaThread import JavaThread
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
import threading
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.media.image.ImageProcessorInputCompositeInterface import ImageProcessorInputCompositeInterface
# from javax.swing.JPanel import JPanel


@java_inherited_overloads
class RotationSpriteImageJPanel(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(JPanel, ImageProcessorInputCompositeInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("imageStrings", None)
        vars(self).setdefault("imageProcessorInput", None)
        vars(self).setdefault("result", None)
        vars(self).setdefault("generateJButton", None)
        vars(self).setdefault("jLabel1", None)
        vars(self).setdefault("jLabel2", None)
        vars(self).setdefault("jLabel3", None)
        vars(self).setdefault("jPanel1", None)
        vars(self).setdefault("jPanel2", None)
        vars(self).setdefault("jPanel3", None)
        vars(self).setdefault("totalAngleJComboBox", None)
        vars(self).setdefault("totalFramesJComboBox", None)
        vars(self).setdefault("writeOverOriginalJCheckBox", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.media.image.ImageStrings import ImageStrings
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.imageStrings = ImageStrings.getInstance()
        if "imageProcessorInput" not in vars(self): self.imageProcessorInput = None
        if "result" not in vars(self): self.result = None
        if "generateJButton" not in vars(self): self.generateJButton = None
        if "jLabel1" not in vars(self): self.jLabel1 = None
        if "jLabel2" not in vars(self): self.jLabel2 = None
        if "jLabel3" not in vars(self): self.jLabel3 = None
        if "jPanel1" not in vars(self): self.jPanel1 = None
        if "jPanel2" not in vars(self): self.jPanel2 = None
        if "jPanel3" not in vars(self): self.jPanel3 = None
        if "totalAngleJComboBox" not in vars(self): self.totalAngleJComboBox = None
        if "totalFramesJComboBox" not in vars(self): self.totalFramesJComboBox = None
        if "writeOverOriginalJCheckBox" not in vars(self): self.writeOverOriginalJCheckBox = None
    

    @java_hints(imageProcessorInput="ImageProcessorInput")
    def __init__(self, imageProcessorInput):
        RotationSpriteImageJPanel._java_defaults(self)
        from ab.org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
        super(RotationSpriteImageJPanel, self).__init__()
        RotationSpriteImageJPanel._init_fields(self)
        self.initComponents()
        self.imageProcessorInput = imageProcessorInput
    

    def process(self):
        from ab.java.io.File import File
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.media.image.ImageJ2SERotationUtil import ImageJ2SERotationUtil
        from ab.org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        _java_listener_owner = self
        class _JavaListenerN66519(JavaThread):
            
            

            def run(self):
                from ab.java.io.File import File
                from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
                from ab.org.allbinary.logic.string.StringMaker import StringMaker
                from ab.org.allbinary.media.image.ImageJ2SERotationUtil import ImageJ2SERotationUtil
                from ab.org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
                from ab.org.allbinary.string.CommonSeps import CommonSeps
                logUtil = LogUtil.getInstance()
                try:
                    generatedBufferedImageArray = None
                    imageProcessorInput = _java_listener_owner.getImageProcessorInput()
                    bufferedImageArray = imageProcessorInput.getBufferedImageArray()
                    for index in range(0, len(bufferedImageArray)):
                        totalFrames = int(_java_listener_owner.totalFramesJComboBox.getSelectedItem())
                        totalAngle = int(_java_listener_owner.totalAngleJComboBox.getSelectedItem())
                        generatedBufferedImageArray = ImageJ2SERotationUtil.getInstance().getRotatedImages(bufferedImageArray[index], totalFrames, totalAngle)
                        _java_listener_owner.result = ImageJ2SERotationUtil.getInstance().createSpriteImage(generatedBufferedImageArray)
                        _java_listener_owner.getParent().repaint()
                        file = imageProcessorInput.getFiles()[index]
                        if not (java_predicate(_java_listener_owner.writeOverOriginalJCheckBox, "isSelected")):
                            filePath = file.getAbsolutePath()
                            extensionIndex = filePath.find(_java_listener_owner.imageStrings.PNG_EXTENSION)
                            filePath = unicode(StringMaker().append(java_substring(filePath, 0, extensionIndex)).append(CommonSeps.getInstance().UNDERSCORE).append("sprite").append(_java_listener_owner.imageStrings.PNG_EXTENSION))
                            logUtil.putF("New File Path: " + (filePath if filePath is not None else "null"), self, _java_listener_owner.commonStrings.RUN)
                            file = File(filePath)
                        isWritten = ImageIO.write(_java_listener_owner.result, _java_listener_owner.imageStrings.PNG, file)
                        logUtil.putF("File: " + java_str(file) + " Wrote: " + java_str(isWritten), self, _java_listener_owner.commonStrings.RUN)
                except Exception as e:
                    logUtil.put(_java_listener_owner.commonStrings.EXCEPTION, self, _java_listener_owner.commonStrings.RUN, e)
        _JavaListenerN66519()
            .start()
    

    def initComponents(self):
        from ab.org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
        from ab.org.jdesktop.layout.GroupLayout import GroupLayout
        from ab.org.jdesktop.layout.LayoutStyle import LayoutStyle
        _java_listener_owner = self
        class _JavaListenerN67932(JPanel):
            
            

            @java_hints(graphics="Graphics")
            def paint(self, graphics):
                if _java_listener_owner.result is not None:
                    graphics.drawImage(_java_listener_owner.result, 0, 0, _java_listener_owner.result.getWidth(None), _java_listener_owner.result.getHeight(None), None)
        self.jPanel1 = _JavaListenerN67932()
            
        self.jPanel2 = JPanel()
        self.totalFramesJComboBox = JComboBox()
        self.jLabel1 = JLabel()
        self.generateJButton = JButton()
        self.totalAngleJComboBox = JComboBox()
        self.jLabel3 = JLabel()
        self.writeOverOriginalJCheckBox = JCheckBox()
        self.jPanel3 = JPanel()
        self.jLabel2 = JLabel()
        jPanel1Layout = GroupLayout(self.jPanel1)
        self.jPanel1.setLayout(jPanel1Layout)
        jPanel1Layout.setHorizontalGroup(jPanel1Layout.createParallelGroup(GroupLayout.LEADING).add(0, 436, 32767))
        jPanel1Layout.setVerticalGroup(jPanel1Layout.createParallelGroup(GroupLayout.LEADING).add(0, 227, 32767))
        self.totalFramesJComboBox.setModel(DefaultComboBoxModel([CommonPhoneStrings.getInstance().FOUR, CommonPhoneStrings.getInstance().NINE, "18", "20", "36"]))
        self.jLabel1.setText("Total Frames:")
        self.generateJButton.setText("Generate")
        _java_listener_owner = self
        class _JavaListenerN68909(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "generateJButtonActionPerformed") else _java_listener_owner).generateJButtonActionPerformed(evt)
        self.generateJButton.addActionListener(_JavaListenerN68909()
            )
        self.totalAngleJComboBox.setModel(DefaultComboBoxModel(["360", "90"]))
        _java_listener_owner = self
        class _JavaListenerN69092(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "totalAngleJComboBoxActionPerformed") else _java_listener_owner).totalAngleJComboBoxActionPerformed(evt)
        self.totalAngleJComboBox.addActionListener(_JavaListenerN69092()
            )
        self.jLabel3.setText("Total Angle:")
        self.writeOverOriginalJCheckBox.setText("Write Over Original")
        jPanel2Layout = GroupLayout(self.jPanel2)
        self.jPanel2.setLayout(jPanel2Layout)
        jPanel2Layout.setHorizontalGroup(jPanel2Layout.createParallelGroup(GroupLayout.LEADING).add(jPanel2Layout.createSequentialGroup().add(8, 8, 8).add(self.jLabel1).addPreferredGap(LayoutStyle.RELATED).add(self.totalFramesJComboBox, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE).addPreferredGap(LayoutStyle.RELATED).add(self.jLabel3).addPreferredGap(LayoutStyle.RELATED).add(self.totalAngleJComboBox, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE).addPreferredGap(LayoutStyle.RELATED).add(self.writeOverOriginalJCheckBox).addPreferredGap(LayoutStyle.RELATED).add(self.generateJButton).addContainerGap(GroupLayout.DEFAULT_SIZE, 32767)))
        jPanel2Layout.setVerticalGroup(jPanel2Layout.createParallelGroup(GroupLayout.LEADING).add(jPanel2Layout.createParallelGroup(GroupLayout.BASELINE).add(self.jLabel1).add(self.totalFramesJComboBox, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE).add(self.generateJButton).add(self.totalAngleJComboBox, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE).add(self.jLabel3).add(self.writeOverOriginalJCheckBox)))
        self.jLabel2.setText("Results:")
        jPanel3Layout = GroupLayout(self.jPanel3)
        self.jPanel3.setLayout(jPanel3Layout)
        jPanel3Layout.setHorizontalGroup(jPanel3Layout.createParallelGroup(GroupLayout.LEADING).add(jPanel3Layout.createSequentialGroup().add(self.jLabel2).addContainerGap(377, 32767)))
        jPanel3Layout.setVerticalGroup(jPanel3Layout.createParallelGroup(GroupLayout.LEADING).add(self.jLabel2))
        layout = GroupLayout(self)
        self.setLayout(layout)
        layout.setHorizontalGroup(layout.createParallelGroup(GroupLayout.LEADING).add(GroupLayout.TRAILING, self.jPanel2, GroupLayout.DEFAULT_SIZE, GroupLayout.DEFAULT_SIZE, 32767).add(layout.createSequentialGroup().addContainerGap().add(self.jPanel3, GroupLayout.DEFAULT_SIZE, GroupLayout.DEFAULT_SIZE, 32767).addContainerGap()).add(self.jPanel1, GroupLayout.DEFAULT_SIZE, GroupLayout.DEFAULT_SIZE, 32767))
        layout.setVerticalGroup(layout.createParallelGroup(GroupLayout.LEADING).add(layout.createSequentialGroup().add(self.jPanel2, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE).addPreferredGap(LayoutStyle.UNRELATED).add(self.jPanel3, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE).addPreferredGap(LayoutStyle.RELATED).add(self.jPanel1, GroupLayout.DEFAULT_SIZE, GroupLayout.DEFAULT_SIZE, 32767)))
    

    @java_hints(evt="ActionEvent")
    def generateJButtonActionPerformed(self, evt):
        self.process()
    

    @java_hints(evt="ActionEvent")
    def totalAngleJComboBoxActionPerformed(self, evt):
        pass
    

    def getImageProcessorInput(self):
        from ab.org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
        return self.imageProcessorInput
    

    @java_hints(imageProcessorInput="ImageProcessorInput")
    def setImageProcessorInput(self, imageProcessorInput):
        from ab.org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
        self.imageProcessorInput = imageProcessorInput
# from java.awt.Graphics import Graphics
# from java.awt.image.BufferedImage import BufferedImage
# from java.awt.image.RenderedImage import RenderedImage
# from java.io.File import File
# from javax.imageio.ImageIO import ImageIO
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.media.image.ImageJ2SERotationUtil import ImageJ2SERotationUtil
# from org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
# from org.allbinary.media.image.ImageStrings import ImageStrings
# from org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from java.awt.event.ActionEvent import ActionEvent
# from java.awt.event.ActionListener import ActionListener
# from javax.swing.DefaultComboBoxModel import DefaultComboBoxModel
# from javax.swing.JButton import JButton
# from javax.swing.JCheckBox import JCheckBox
# from javax.swing.JComboBox import JComboBox
# from javax.swing.JLabel import JLabel
# from org.jdesktop.layout.GroupLayout import GroupLayout
# from org.jdesktop.layout.LayoutStyle import LayoutStyle


