#! /usr/bin/env python
#                                                      24 October 2012
#               Andrew J. Worth
#               andy@neuromorphometrics.com
#
#               Neuromorphometrics
#               22 Westminster Street
#               Somerville, MA  02144-1630  USA
#
#               http://neuromorphometrics.com
#
#*********************************************************************
#*                                                                   *
#*  (c) Copyright 2012 Neuromorphometrics      All rights reserved   *
#*                                                                   *
#*********************************************************************

import sys
import os
from optparse import OptionParser
from xml.dom import minidom

usage = "usage: %prog \n\nUses a list of parc unit abbrevs to create SegMentor script segments for processing them."
parser = OptionParser(usage)

parser.add_option("-v", action="store_true", dest="verbose", default=False,
                  help="say what is going on, "
                  "[default: %default]")
parser.add_option("-q", action="store_false", dest="verbose",
                  help="don't say what is going on")
(options, args) = parser.parse_args()

# --------------------------------------------------------------------
# This script reads this text file that lists Parcellation Units:
#
parcUnitFileName = "./ParcUnits.txt" # lines of 'PU rSeed rNum lSeed lNum'
#
# It creates 2 files (right and left) for each PU:
#
#   lpuFileName = "3.1." + strNumPU + ".Left" + PU + ".xml"
#   rpuFileName = "3.2." + strNumPU + ".Right" + PU + ".xml"
#
# These files are grouped into "parts".  The maximum number of
# PUs in a part is:
maxNumInAPart = 10 
#
# Each part is pointed to by these task files:
#
#    lpName = "3.1.00.LeftPUsPart" + strPartNum + ".xml"
#    rpName = "3.2.00.RightPUsPart" + strPartNum + ".xml"
#
# Finally, each of these parts is pointed to by "meta" task files:
path = 'cbmparce/DrawAndGo'
lPre = '3.3.'
rPre = '3.4.'
lMetaPartFileName = lPre+'LeftParcUnits'  # .xml is added later
rMetaPartFileName = rPre+'RightParcUnits' # .xml is added later

# --------------------------------------------------------------------
#
# Get lists of structures from the default label files
#
#   ./Data/defaultLabel.xml
#   ./Data/parcLabels.xml
#   ./Data/sulciLabels.xml
#
#  Labels look like:
#
#   <Label>
#     <Name>Left Accumbens Area</Name>
#     <Number>30</Number>
#     <RGBColor>255 165 0</RGBColor>
#   </Label>

maxLabelNum = 0

labelList = [ ]
labelNums = [ ]
labelColors = [ ]

fullName = '../../../../Labels/parcLabels.xml'
if os.access(fullName,os.F_OK):
    print fullName, " exists"
    xmldoc = minidom.parse(fullName)
    labelListXML = xmldoc.getElementsByTagName("Label")
    for label in labelListXML:
        name = label.getElementsByTagName("Name")
        # print name[0].firstChild.data
        labelList.append(name[0].firstChild.data)
        uNumber = label.getElementsByTagName("Number")
        number = int(uNumber[0].firstChild.data)
        if number > maxLabelNum:
            maxLabelNum = number
        labelNums.append(number)
        uColor = label.getElementsByTagName("RGBColor")
        t = uColor[0].firstChild.data.split()
        color = t[0] + ' ' + t[1] + ' ' + t[2]
        labelColors.append(color)
    print "maxLabelNum  ", maxLabelNum 
else:
    print fullName, " does not exist"

if options.verbose:
  for ii, label in enumerate(labelList):
    print '{}  {:11}  {}'.format(labelNums[ii],labelColors[ii],label)

# --------------------------------------------------------------------
# Set up for Initial Files

partNum = 1
strPartNum = str(partNum)
if len(strPartNum) < 2:
  strPartNum = '0' + strPartNum 

numInThisPart = 0

# --------------------------------------------------------------------
# Main - read file, for each PU, add to SegMentor scripts

# File format WAS lines with: 'PU rSeed rDir lSeed lDir'
# File format is lines with:  'PU rSeed rNum lSeed lNum'
numPU = 1
f = open(parcUnitFileName,'r')
for lin in f:
  #print "'%s'" % lin
  splitLin = lin.split()
  PU    = splitLin[0].strip() # abbreviation of PU
  rSeed = splitLin[1]         # right PU seed loc: Below Above Left Right
  rNum  = splitLin[2]         # right PU # contour vox to follow before set seed
  #rDir  = splitLin[2]         # right PU extraction direction: u d l r NOT USED
  lSeed = splitLin[3]         # left PU seed loc: Below Above Left Right
  lNum  = splitLin[4]         # left PU # contour vox to follow before set seed 
  #lDir  = splitLin[2]         # left PU extraction direction: u d l r NOT USED
  #print "'%s' %s %s - %s %s" % (PU, rSeed, rDir, lSeed, lDir)
  # rPU = 'Right ' + PU + ' '  why did I add this space/
  rPU = 'Right ' + PU
  #print "'%s'" % rPU

  index = labelList.index(rPU)
  if options.verbose:
    print '"'+labelList[index]+'" "'+\
          str(labelNums[index])+'" "'+labelColors[index]+'"'

  # if it is not present, that will barf so change the PU name in the text file
  theName = labelList[index][6:] # everything but "Right "

  # Get a 0 padded string for the number of this PU in the file
  strNumPU = str(numPU)
  if len(strNumPU) < 2:
    strNumPU = "0" + strNumPU

  # --------------------------------------------------------------------
  # Create Left PU files
  lpuFile     = lPre + strNumPU + ".Left" + PU
  lpuFileName = lpuFile + ".xml"
  print "creating ", lpuFileName 
  lpuf = open(lpuFileName,'w')
  lpuf.write('<?xml version="1.0"?>\n')
  lpuf.write('\n')
  lpuf.write('<segmentorscript>\n')
  lpuf.write('\n')

  lpuf.write('<interpretC goon="yes" doonload="yes" ')
  lpuf.write('url="html/'+path+'/WhichPLstodrawtomarkPUs.html">\n')
  lpuf.write('<![CDATA[ int main(void) {\n')
  lpuf.write('  SMI_SetCurContourByName("Left '+theName+'");\n')
  lpuf.write('  SMI_SetTool("DRAWTOOL");\n')
  lpuf.write('  }\n')
  lpuf.write(']]></interpretC>\n')
  lpuf.write('\n')

  lpuf.write('<showtext goon="no" ')
  lpuf.write('url="html/'+path+'/WhichPLstodrawtomarkPUs.html">\n')
  lpuf.write(' Draw contour lines on all slices for\n')
  lpuf.write(' \n')
  lpuf.write('@C2Left '+theName+'.  \n')
  lpuf.write(' \n')
  if lSeed == 'B':
    lpuf.write('@C3Seed Below\n')
  elif lSeed == 'A':
    lpuf.write('@C3Seed Above\n')
  elif lSeed == 'L':
    lpuf.write('@C3Seed Left\n')
  elif lSeed == 'R':
    lpuf.write('@C3Seed Right\n')
  lpuf.write(' \n')
  lpuf.write(" When you are done, press 'a' to finish.\n")
  lpuf.write(" This script will save the contours and\n")
  lpuf.write(" then go on.\n")
  lpuf.write(" Extraction and labeling will proceed\n")
  lpuf.write(" off-line and corrections can be made\n")
  lpuf.write(" later as necessary.\n")
  lpuf.write('</showtext>\n')
  lpuf.write('\n')

  lpuf.write('<interpretC goon="yes" ')
  lpuf.write('url="html/'+path+'/WhichPLstodrawtomarkPUs.html">\n')
  lpuf.write('<![CDATA[ int main(void) {\n')
  lpuf.write('  SMI_GetPIDStr(pidstr);           // PID\n')
  lpuf.write('  SMI_GetSCNStr(scnstr);           // SCN\n')
  lpuf.write('  SMI_GetSEGStr(segstr);           // SEG\n')
  lpuf.write('  strcat(pidpath,"Data/",pidstr);  // Data/PID\n')
  lpuf.write('  strcat(pidpath,pidpath,"/");     // Data/PID/\n')
  lpuf.write('  strcat(scnpath,pidpath,scnstr);  // Data/PID/SCN\n')
  lpuf.write('  strcat(otlpath,scnpath,"/otl/"); // Data/PID/SCN/otl\n')
  cName = "glm_contour_LeftPUs.bushort.gz"
  lpuf.write('  strcat(fullName,otlpath,"'+cName+'");\n')
  lpuf.write('  SMI_SaveContour(fullName);\n')
  lpuf.write('  }\n')
  lpuf.write(']]></interpretC>\n')
  lpuf.write('\n')

  lpuf.write('</segmentorscript>\n')
  lpuf.close()

  # --------------------------------------------------------------------
  # Create Right PU file
  rpuFile     = rPre + strNumPU + ".Right" + PU
  rpuFileName = rpuFile + ".xml"
  print "creating ", rpuFileName 
  rpuf = open(rpuFileName,'w')
  rpuf.write('<?xml version="1.0"?>\n')
  rpuf.write('\n')
  rpuf.write('<segmentorscript>\n')
  rpuf.write('\n')

  rpuf.write('<interpretC goon="yes" doonload="yes" ')
  rpuf.write('url="html/'+path+'/WhichPLstodrawtomarkPUs.html">\n')
  rpuf.write('<![CDATA[ int main(void) {\n')
  rpuf.write('  SMI_SetCurContourByName("Right '+theName+'");\n')
  rpuf.write('  SMI_SetTool("DRAWTOOL");\n')
  rpuf.write('  }\n')
  rpuf.write(']]></interpretC>\n')
  rpuf.write('\n')

  rpuf.write('<showtext goon="no" ')
  rpuf.write('url="html/'+path+'/WhichPLstodrawtomarkPUs.html">\n')
  rpuf.write(' Draw contour lines on all slices for\n')
  rpuf.write(' \n')
  rpuf.write('@C2Right '+theName+'.  \n')
  rpuf.write(' \n')
  if rSeed == 'B':
    rpuf.write('@C3Seed Below\n')
  elif rSeed == 'A':
    rpuf.write('@C3Seed Above\n')
  elif rSeed == 'L':
    rpuf.write('@C3Seed Left\n')
  elif rSeed == 'R':
    rpuf.write('@C3Seed Right\n')
  rpuf.write(' \n')
  rpuf.write(" When you are done, press 'a' to finish.\n")
  rpuf.write(" This script will save the contours and\n")
  rpuf.write(" then go on.\n")
  rpuf.write(" Extraction and labeling will proceed\n")
  rpuf.write(" off-line and corrections can be made\n")
  rpuf.write(" later as necessary.\n")
  rpuf.write('</showtext>\n')
  rpuf.write('\n')

  rpuf.write('<interpretC goon="yes" ')
  rpuf.write('url="html/'+path+'/WhichPLstodrawtomarkPUs.html">\n')
  rpuf.write('<![CDATA[ int main(void) {\n')
  rpuf.write('  SMI_GetPIDStr(pidstr);           // PID\n')
  rpuf.write('  SMI_GetSCNStr(scnstr);           // SCN\n')
  rpuf.write('  SMI_GetSEGStr(segstr);           // SEG\n')
  rpuf.write('  strcat(pidpath,"Data/",pidstr);  // Data/PID\n')
  rpuf.write('  strcat(pidpath,pidpath,"/");     // Data/PID/\n')
  rpuf.write('  strcat(scnpath,pidpath,scnstr);  // Data/PID/SCN\n')
  rpuf.write('  strcat(otlpath,scnpath,"/otl/"); // Data/PID/SCN/otl\n')
  cName = "glm_contour_RightPUs.bushort.gz"
  rpuf.write('  strcat(fullName,otlpath,"'+cName+'");\n')
  rpuf.write('  SMI_SaveContour(fullName);\n')
  rpuf.write('  }\n')
  rpuf.write(']]></interpretC>\n')
  rpuf.write('\n')

  rpuf.write('</segmentorscript>\n')
  rpuf.close()

  # --------------------------------------------------------------------
  # Add this PU to Left and Right Part files
  numInThisPart += 1
  if numInThisPart > maxNumInAPart: # than close old, start anew
    # finish off old
    lpfile.write('</task>')
    lpfile.write('')
    lpfile.write('</segmentorscript>')
    lpfile.close()
    rpfile.write('</task>')
    rpfile.write('')
    rpfile.write('</segmentorscript>')
    rpfile.close()

    # Get ready for new part files (created in next if statement)
    numInThisPart = 1
    partNum += 1
    strPartNum = str(partNum)
    if len(strPartNum) < 2:
      strPartNum = '0' + strPartNum 

  if numInThisPart == 1: # then create new files
    lpName = lPre+"00.LeftPUsPart" + strPartNum + ".xml"
    rpName = rPre+"00.RightPUsPart" + strPartNum + ".xml"
    lpfile = open(lpName,'w')
    rpfile = open(rpName,'w')
    lpfile.write('<?xml version="1.0"?>\n')
    lpfile.write('\n')
    lpfile.write('<segmentorscript>\n')
    lpfile.write('\n')
    lpfile.write('<showtext goon="no" doonload="yes" ')
    lpfile.write('url="html/'+path+'/WhichPLstodrawtomarkPUs.html">\n')
    lpfile.write('Left Parcellation Part '+strPartNum+'\n')
    lpfile.write(' \n')
    lpfile.write("Hit the 'a' to continue...  \n")
    lpfile.write('</showtext>\n')
    lpfile.write('\n')
    l = "Left Parcellation Part " + strPartNum
    lpfile.write('<task label="'+l+'" url="html/'+path+'/index.html">\n')
    lpfile.write('\n')
    rpfile.write('<?xml version="1.0"?>\n')
    rpfile.write('\n')
    rpfile.write('<segmentorscript>\n')
    rpfile.write('\n')
    rpfile.write('<showtext goon="no" doonload="yes" ')
    rpfile.write('url="html/'+path+'/WhichPLstodrawtomarkPUs.html">\n')
    rpfile.write('Right Parcellation Part '+strPartNum+'\n')
    rpfile.write(' \n')
    rpfile.write("Hit the 'a' to continue...  \n")
    rpfile.write('</showtext>\n')
    rpfile.write('\n')
    l = "Right Parcellation Part " + strPartNum
    rpfile.write('<task label="'+l+'" url="html/'+path+'/index.html">\n')
    rpfile.write('\n')

  # Add PU file to current Part files
  lpfile.write('  <choice>')
  s = lPre + strNumPU + " Left " + PU
  lpfile.write('  <condition_text>'+s+'</condition_text>\n')
  lpfile.write('  <filename>xml/'+path+'/'+lpuFileName+'</filename>\n')
  lpfile.write('  </choice>\n')
  lpfile.write('\n')
  rpfile.write('  <choice>\n')
  s = rPre + strNumPU + " Right " + PU
  rpfile.write('  <condition_text>'+s+'</condition_text>\n')
  rpfile.write('  <filename>xml/'+path+'/'+rpuFileName+'</filename>\n')
  rpfile.write('  </choice>\n')
  rpfile.write('\n')

  print " "
  numPU += 1

# --------------------------------------------------------------------
# finish last part files
lpfile.write('</task>\n')
lpfile.write('\n')
lpfile.write('</segmentorscript>\n')
lpfile.close()
rpfile.write('</task>\n')
rpfile.write('\n')
rpfile.write('</segmentorscript>\n')
rpfile.close()

f.close()

# --------------------------------------------------------------------
#  Write left meta part file
lmf = open(lMetaPartFileName+'.xml','w')
lmf.write('<?xml version="1.0"?>\n')
lmf.write('\n')
lmf.write('<segmentorscript>\n')
lmf.write('\n')

lmf.write('<interpretC goon="yes" doonload="yes" >\n')
lmf.write('<![CDATA[ int main(void) {\n')
lmf.write('  SMI_GetPIDStr(pidstr);           // PID\n')
lmf.write('  SMI_GetSCNStr(scnstr);           // SCN\n')
lmf.write('  SMI_GetSEGStr(segstr);           // SEG\n')
lmf.write('  strcat(pidpath,"Data/",pidstr);  // Data/PID\n')
lmf.write('  strcat(pidpath,pidpath,"/");     // Data/PID/\n')
lmf.write('  strcat(scnpath,pidpath,scnstr);  // Data/PID/SCN\n')
lmf.write('  strcat(otlpath,scnpath,"/otl/"); // Data/PID/SCN/otl\n')
lmf.write('  strcat(fullpath,otlpath,"glm_contour_LeftPUs.bushort.gz");\n');
lmf.write('  SMI_LoadContour(fullpath);\n')
lmf.write('  }\n')
lmf.write(']]></interpretC>\n')
lmf.write('\n')

lmf.write('<showtext goon="no" doonload="yes" ')
lmf.write('url="html/'+path+'/WhichPLstodrawtomarkPUs.html">\n')
lmf.write(lMetaPartFileName+'\n')
lmf.write('This SegMentor script is your guide for \n')
lmf.write('labeling the Left Parcellation Units.\n')
lmf.write(' \n')
lmf.write("Hit the 'a' key to begin...\n")
lmf.write('</showtext>\n')
lmf.write('\n')
lmf.write('<task label="CBM Parcellation" url="html/'+path+'/index.html">\n')

for nn in range (1, partNum+1):
  if nn < 10:
    zN = '0'+ str(nn)
  else:
    zN = str(nn)
  tFileName = lPre+'00.LeftPUsPart'+zN+'.xml'
  lmf.write('<choice>\n')
  lmf.write('  <condition_text>'+lPre+'00. Left PUs Part '+zN+'</condition_text>\n')
  lmf.write('  <filename>xml/'+path+'/'+tFileName+'</filename>\n')
  lmf.write('</choice>\n')
  lmf.write('\n')

lmf.write('<choice>\n')
lmf.write('  <condition_text>'+lPre+'00. Extract Left PUs</condition_text>\n')
lmf.write('  <filename>xml/'+path+'/'+lPre+'e.Left.xml</filename>\n')
lmf.write('</choice>\n')
lmf.write('\n')

lmf.write('<choice>\n')
lmf.write('  <condition_text>'+lPre+'00. Check Left PUs</condition_text>\n')
lmf.write('  <filename>xml/'+path+'/'+lPre+'CheckParcLines.xml</filename>\n')
lmf.write('</choice>\n')
lmf.write('\n')

lmf.write('</task>\n')
lmf.write('\n')
lmf.write('<showtext goon="yes" \n')
lmf.write('url="html/'+path+'/index.html">\n')
lmf.write('Done.\n')
lmf.write('</showtext>\n')
lmf.write('\n')
lmf.write('</segmentorscript>\n')
lmf.close()

#  Write right meta part file
rmf = open(rMetaPartFileName+'.xml','w')
rmf.write('<?xml version="1.0"?>\n')
rmf.write('\n')
rmf.write('<segmentorscript>\n')
rmf.write('\n')

rmf.write('<interpretC goon="yes" doonload="yes" >\n')
rmf.write('<![CDATA[ int main(void) {\n')
rmf.write('  SMI_GetPIDStr(pidstr);           // PID\n')
rmf.write('  SMI_GetSCNStr(scnstr);           // SCN\n')
rmf.write('  SMI_GetSEGStr(segstr);           // SEG\n')
rmf.write('  strcat(pidpath,"Data/",pidstr);  // Data/PID\n')
rmf.write('  strcat(pidpath,pidpath,"/");     // Data/PID/\n')
rmf.write('  strcat(scnpath,pidpath,scnstr);  // Data/PID/SCN\n')
rmf.write('  strcat(otlpath,scnpath,"/otl/"); // Data/PID/SCN/otl\n')
rmf.write('  strcat(fullpath,otlpath,"glm_contour_RightPUs.bushort.gz");\n');
rmf.write('  SMI_LoadContour(fullpath);\n')
rmf.write('  }\n')
rmf.write(']]></interpretC>\n')
rmf.write('\n')

rmf.write('<showtext goon="no" doonload="yes" \n')
rmf.write('url="html/'+path+'/WhichPLstodrawtomarkPUs.html">\n')
rmf.write(rMetaPartFileName+'\n')
rmf.write('This SegMentor script is your guide for \n')
rmf.write('labeling the Right Parcellation Units.\n')
rmf.write(' \n')
rmf.write("Hit the 'a' key to begin...\n")
rmf.write('</showtext>\n')
rmf.write('\n')
rmf.write('<task label="CBM Parcellation" url="html/'+path+'/index.html">\n')

for nn in range (1, partNum+1):
  if nn < 10:
    zN = '0'+ str(nn)
  else:
    zN = str(nn)
  tFileName = rPre+'00.RightPUsPart'+zN+'.xml'
  rmf.write('<choice>\n')
  rmf.write('  <condition_text>'+rPre+'00. Right PUs Part '+zN+'</condition_text>\n')
  rmf.write('  <filename>xml/'+path+'/'+tFileName+'</filename>\n')
  rmf.write('</choice>\n')
  rmf.write('\n')

rmf.write('<choice>\n')
rmf.write('  <condition_text>'+rPre+'00. Extract Right PUs</condition_text>\n')
rmf.write('  <filename>xml/'+path+'/'+rPre+'e.Right.xml</filename>\n')
rmf.write('</choice>\n')
rmf.write('\n')

rmf.write('<choice>\n')
rmf.write('  <condition_text>'+rPre+'00. Check Right PUs</condition_text>\n')
rmf.write('  <filename>xml/'+path+'/'+rPre+'CheckParcLines.xml</filename>\n')
rmf.write('</choice>\n')
rmf.write('\n')

rmf.write('</task>\n')
rmf.write('\n')
rmf.write('<showtext goon="yes" \n')
rmf.write('url="html/'+path+'/index.html">\n')
rmf.write('Done.\n')
rmf.write('</showtext>\n')
rmf.write('\n')
rmf.write('</segmentorscript>\n')
rmf.close()

# --------------------------------------------------------------------
print "That's all she wrote."
sys.exit()

# vi:set autoindent ts=2 sw=2 expandtab : See Vim, :help 'modeline'
